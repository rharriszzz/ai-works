"""Exploratory timing and pitch diagnostics for an authorized local mono WAV.

Requires NumPy and SciPy. All times in seconds. No network or media export.
"""
import argparse

import numpy as np
from scipy import signal
from scipy.io import wavfile

NOTES = 'C C# D D# E F F# G G# A A# B'.split()


def read(path):
    sr, x = wavfile.read(path)
    if x.ndim != 1 or sr < 8000 or len(x) < sr:
        raise ValueError('Supply at least one second of mono audio at >=8 kHz')
    return signal.resample_poly(x.astype(float), 12000, sr)


def features(x):
    # 100 frames/second. Log compression limits domination by loud hits.
    f, t, spec = signal.stft(x, 12000, nperseg=1200, noverlap=1080, nfft=4096)
    mag = np.abs(spec)
    scale = np.max(mag) or 1
    flux = np.maximum(0, np.diff(np.log1p(1000*mag/scale), axis=1)).sum(axis=0)
    attacks = np.r_[0, flux]
    # Local spectral peaks only, folded to pitch class. Includes overtones.
    peaks = (mag > np.roll(mag, 1, 0)) & (mag > np.roll(mag, -1, 0))
    rows, cols = np.where(peaks & (f[:, None] >= 48) & (f[:, None] <= 1100))
    pc = np.round(69 + 12*np.log2(f[rows]/440)).astype(int) % 12
    chroma = np.zeros((12, len(t)))
    np.add.at(chroma, (pc, cols), mag[rows, cols])
    return t, attacks, chroma


def pulse(x):
    x = x - x.mean()
    ac = signal.correlate(x, x)[len(x)-1:]
    if not ac[0]:
        return []
    peaks = signal.find_peaks(ac)[0]
    peaks = [i for i in peaks if 19 <= i <= 120 and ac[i] > 0]
    return [(round(float(6000/i), 1), round(float(ac[i]/ac[0]), 3))
            for i in sorted(peaks, key=lambda i: -ac[i])[:5]]


def pitch(x):
    """Local periodicity candidate for a relatively exposed voice or instrument."""
    x = x - x.mean()
    ac = signal.correlate(x, x)[len(x)-1:]
    peaks = signal.find_peaks(ac)[0]
    peaks = peaks[(peaks >= 17) & (peaks <= 150)]
    if not len(peaks) or ac[peaks].max() < .5*ac[0]:
        return None
    lag = peaks[ac[peaks] >= .92*ac[peaks].max()][0]
    return round(12000/lag)


def track_features(x):
    """Use 30-second blocks to bound STFT memory. Inspect joins by ear."""
    parts = []
    for start in range(0, len(x), 360000):
        chunk = x[start:start+360000]
        if len(chunk) < 1200:
            chunk = np.pad(chunk, (0, 1200-len(chunk)))
        _, a, c = features(chunk)
        parts.append((a[:-1], c[:, :-1]))
    a = np.concatenate([p[0] for p in parts])
    c = np.concatenate([p[1] for p in parts], axis=1)
    length = (len(x)+119)//120
    return np.arange(length)/100, a[:length], c[:, :length]


def repeats(c, start, length=12):
    """Cosine similarity of 100 ms pitch-class sums. Returns review cues."""
    n = c.shape[1]//10
    size, first = round(length*10), round(start*10)
    if size < 1 or first < 0 or first+size > n:
        raise ValueError('Reference passage outside window')
    v = np.sqrt(c[:, :10*n].reshape(12, n, 10).sum(axis=2))
    v -= v.mean(axis=1, keepdims=True)
    ref = v[:, first:first+size]
    dot = sum(signal.correlate(x, y, mode='valid') for x, y in zip(v, ref))
    norm = np.sqrt(np.convolve((v*v).sum(axis=0), np.ones(size), 'valid') * (ref*ref).sum())
    scores = np.divide(dot, norm, out=np.zeros_like(dot), where=norm > 0)
    peaks = signal.find_peaks(np.r_[-1, scores, -1], distance=100)[0]-1
    return [(int(k)/10, round(float(scores[k]), 3))
            for k in sorted(peaks, key=lambda i: -scores[i])[:5] if scores[k] > 0]


def key_candidates(c):
    """Krumhansl–Kessler profile fits. Bass and harmonics can dominate."""
    profiles = {
        'major': [6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88],
        'minor': [6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17],
    }
    weights = c.sum(axis=1)
    if not np.ptp(weights):
        return []
    fits = [(float(np.corrcoef(np.roll(profile, i), weights)[0, 1]), note, mode)
            for mode, profile in profiles.items() for i, note in enumerate(NOTES)]
    return [(note, mode, round(r, 2)) for r, note, mode in sorted(fits, reverse=True)[:3]]


def grid_phase(t, a, bpm):
    """First pulse maximizing mean attack strength on a short, fixed grid."""
    if bpm <= 0 or t[-1] - t[0] < 120/bpm or not np.ptp(a):
        return None
    period = 60/bpm
    beats = np.arange(t[0], t[-1] + .01-period, period)
    offsets = np.arange(0, period, .01)
    strengths = [np.interp(beats+x, t, a).mean() for x in offsets]
    return round(float(t[0]+offsets[np.argmax(strengths)]), 3)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('wav')
    p.add_argument('start', type=float)
    p.add_argument('end', type=float)
    p.add_argument('--step', type=float, default=2)
    p.add_argument('--match', type=float, help='find returns of a passage starting here (absolute time)')
    p.add_argument('--match-length', type=float, default=12,
                   help='passage length in seconds for --match (default 12, nearest 0.1 s)')
    p.add_argument('--grid', type=float, help='try a fixed BPM over the window')
    args = p.parse_args()
    x = read(args.wav)
    if not (0 <= args.start < args.end <= len(x)/12000 and args.step >= .05):
        p.error('Check window and step (minimum 0.05 seconds)')
    x = x[round(12000*args.start):round(12000*args.end)]
    if len(x) < 12000:
        p.error('Choose at least one second')
    t, a, c = track_features(x)
    t += args.start
    print('BPM candidates and correlation', pulse(a))
    print('Key candidates and profile correlation', key_candidates(c))
    if args.grid is not None:
        print('First grid pulse', grid_phase(t, a, args.grid))
    if args.match is not None:
        print('Similar passages (seconds from window start, cosine)',
              repeats(c, args.match-args.start, args.match_length))
    hits = signal.find_peaks(a, distance=12, prominence=np.std(a))[0]
    print('Onsets', np.round(t[hits], 2).tolist())
    print('Start | strongest pitch classes | periodicity (Hz, first 80 ms)')
    for u in np.arange(args.start, args.end, args.step):
        v = c[:, (t >= u) & (t < u + args.step)].sum(axis=1)
        i = round(12000*(u-args.start))
        names = [NOTES[j] for j in v.argsort()[::-1][:3] if v[j]]
        print(round(u, 3), ' '.join(names), pitch(x[i:i+960]) if i+960 <= len(x) else None)


if __name__ == '__main__':
    main()
