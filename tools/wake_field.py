"""Sample the Re = 50 approximation in Padhi, Hexagon 2612.13011v1, §10.

Input is prod/final_proof at jaideepsaipadhi/the-strouhal-prize commit
7133f34addb4ccad225891c550afb4a70cabc25e. Only the four files below are needed.
Reproduction uses numpy 2.5.3 and scipy 1.18.1. The output is a picture of
vorticity, not a bound on the error or a Navier–Stokes existence check.
"""
from argparse import ArgumentParser
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import tarfile
import zlib

FILES = {
    'data/re50/run915/inputs.tar.xz': '6e97d33195ba3ee5e4607ff117779a17dae604703923c4625eccfd53cd28ab05',
    'data/re50/run915/orbit914b.tar.xz': 'ea975e5f40f334479c89495b55e7cb4c6f12b0fa6dc8394638378c3e134105de',
    'data/re50/final/i_wake0.npz': 'c7d6559c7e085a95a43477e8dea9c9cb2dd9f38e14810296d14e2e67df4f7f58',
    'scripts/a919/wakepot.npz': '672f4813c40a6bd719bcb2d7d751c74695f70a490efb452df88199f48c718f54',
}
PARTS = 'i_wake0 y6f i_b4 i_f5 d4 e4 t4 u4 c3 g1'.split()
WIDTH, HEIGHT, SCALE = 640, 112, 2048


def sources(root):
    for key, digest in FILES.items():
        f = root/key
        if sha256(f.read_bytes()).hexdigest() != digest:
            raise ValueError('Unexpected version of '+key)
        if key.endswith('.npz'):
            yield f.stem, f
        else:
            with tarfile.open(f, 'r|xz') as src:
                for member in src:
                    name = Path(member.name)
                    if member.isfile() and name.suffix == '.npz' and name.stem in PARTS:
                        yield name.stem, BytesIO(src.extractfile(member).read())


def load(root):
    import numpy as np
    from scipy.interpolate import NdBSpline
    pieces = {}
    for name, data in sources(root):
        with np.load(data, allow_pickle=False) as rec:
            if name == 'wakepot':
                potential = dict(rec)
                continue
            degree = int(rec['PD'])
            row = np.asarray(rec['c'][0], dtype=float)
            # Axis values vanish for the odd angular extensions. For even
            # extensions, repeat the first and last coefficients instead.
            coeff = np.pad(row, ((0, 0), (1, 1), (0, 0)))
            for j in range(row.shape[-1]):
                if ((j+1)//2) % 2:
                    coeff[:, 0, j] = row[:, 0, j]
                    coeff[:, -1, j] = row[:, -1, j]
            knots = np.log(rec['rk']), np.linspace(0, 1, int(rec['nxi'])+1)
            knots = tuple(np.pad(k, degree, mode='edge') for k in knots)
            pieces[name] = NdBSpline(knots, coeff, degree, extrapolate=False)
    return [pieces[n] for n in PARTS], potential


def coordinates(rho, angle):
    """Invert the angular map of section 10 by monotone bisection."""
    import numpy as np
    r = np.exp(rho)
    c = (1/2.2**2 + r*r/(4*(r+100)))**-.5
    def bisect(high, test):
        a, b = np.zeros_like(rho), np.full_like(rho, high)
        for _ in range(54):
            m = (a+b)*.5
            left = test(m)
            a, b = np.where(left, a, m), np.where(left, m, b)
        return (a+b)*.5
    gamma = bisect(20., lambda g: c*(.98+.02*np.sinh(g)/g) >= np.pi)
    return bisect(1., lambda v: c*(.98*v+.02*np.sinh(gamma*v)/gamma) >= angle)


def stream(splines, w, rho, angle):
    """Components of the stream function, omitting the curl-free uniform stream."""
    import numpy as np
    from scipy.special import erfc
    alpha = coordinates(rho, angle)
    pts = np.column_stack((rho, alpha))
    values = np.zeros((len(rho), 35))
    for spline in splines:
        u = spline(pts)
        values[:, :u.shape[1]] += u
    values[:, 0] += (2*np.exp(-5*rho)-3*np.exp(-3*rho))*np.sin(angle)
    def potential(theta, high):
        total = np.zeros_like(rho)
        z = .5*(rho+1j*theta)
        for n, j, kind, co in zip(w['n'], w['j'], w['kind'], w['co']):
            if (n > w['nlow']) == high:
                term = np.exp(-n*z)*(z-.5j*np.pi)**int(j)
                total += co*(term.imag if kind else term.real)
        return total
    for i in range(2):
        switch = .5*erfc(-w['be'][i]*(rho-np.log(w['rm'][i])))
        values[:, 0] += switch*(potential(angle, i)-(1-alpha)*potential(0, i))
    return values


def vorticity(model, x, y, h=.00025):
    """In log polar coordinates curl(ψ_y,−ψ_x) = −(ψ_ρρ+ψ_θθ)/r²."""
    import numpy as np
    rho, theta = np.log(np.hypot(x, y)), np.arctan2(y, x)
    if (rho < 2*h).any() or (rho > np.log(35)).any() or (theta < 2*h).any() or (theta > np.pi-2*h).any():
        raise ValueError('Differencing stencil leaves the near wake grid')
    lap = -60*stream(*model, rho, theta)
    for delta, coeff in [(h, 16), (-h, 16), (2*h, -1), (-2*h, -1)]:
        lap += coeff*(stream(*model, rho+delta, theta)+stream(*model, rho, theta+delta))
    omega = -lap*np.exp(-2*rho[:, None])/(12*h*h)
    omega[:, 1:] *= np.sqrt(2)  # browser uses plain sines and cosines
    return omega


def generate(model):
    import numpy as np
    y, x = np.mgrid[0:HEIGHT, 0:WIDTH]
    x, y = (x.ravel()+.5)/20-3, (y.ravel()+.5)/20
    outside = np.flatnonzero(x*x+y*y > 1)
    data = np.zeros((len(x), 35))
    for i in range(0, len(outside), 4096):
        k = outside[i:i+4096]
        data[k] = vorticity(model, x[k], y[k])
    if not np.all(np.isfinite(data)) or np.max(np.abs(data))*SCALE >= 32767:
        raise ValueError('Invalid sample range')
    quant = np.rint(data*SCALE).astype('<i2')
    print('Outside pixels:', len(outside),
          'largest sum of absolute quantization errors:', abs(data-quant/SCALE).sum(axis=1).max())
    compressed = zlib.compress(quant.T.tobytes(), 9)
    return dict(width=WIDTH, half=HEIGHT, scale=SCALE,
                data=b64encode(compressed).decode('ascii'))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--output', type=Path, help='write a compact field for the browser')
    args = parser.parse_args()
    import numpy as np
    model = load(args.root)
    x, y = np.array([-.55, 1.25, 4., 11., 22., 28.]), np.array([1.1, .5, 1.5, .9, 1.1, 1.7])
    a = vorticity(model, x, y)
    b = vorticity(model, x, y, .0005)
    print('Largest step-size discrepancy at six points:', np.max(np.abs(a-b)))
    if args.output:
        text = json.dumps(generate(model), separators=(',', ':'))
        args.output.write_text(('const wakeField = '+text+';' if args.output.suffix == '.js' else text)+'\n')
