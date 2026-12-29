"""Refit Fu & Dabiri Fig. 6b, starting from their fitted echo frequencies.

Requires SciPy for the Student quantile. With no argument fetch the Caltech
archive. Pass a path to METE_data.zip to run offline. CC BY 4.0 source data
and original uncertainty model: https://data.caltech.edu/records/mvvy2-a1f31
"""
import csv
import io
import json
import math
import statistics
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile

SOURCE = 'https://data.caltech.edu/api/records/mvvy2-a1f31/files/METE_data.zip/content'


def fit(x, y, dx, dy, gain):
    from scipy.stats import t
    n = len(x)
    slope, intercept = statistics.linear_regression(x, y)
    xm, ym = statistics.mean(x), statistics.mean(y)
    ssx = sum((a - xm)**2 for a in x)
    # Combine residual scatter, pre/post drift, fitted frequency errors and
    # the shared reference thermometer gain. See reproduce_temperature.m.
    ssr = sum((b - intercept - slope*a)**2 for a, b in zip(x, y, strict=True))
    ols = ssr / ((n - 2) * ssx)
    drift = sum(((b - ym - 2*slope*(a - xm))*err/ssx)**2
                for a, b, err in zip(x, y, dx, strict=True))
    freq = sum(((a - xm)*err/ssx)**2 for a, err in zip(x, dy, strict=True))
    variance = ols + drift + freq + (slope*gain)**2
    df = (n - 2) * (variance / ols)**2
    return slope, float(t.ppf(.975, df)) * math.sqrt(variance)


def read_points(archive):
    def rows(path):
        return list(csv.DictReader(io.StringIO(archive.read(path).decode('utf-8-sig'))))

    points = rows('supporting/calibration/temperature_points.csv')
    readings = rows('measurements/thermometer_snapshots.csv')
    plotted = rows('figures/Figure6b_calibration.csv')
    if len(points) != 25 or len(readings) != 100 or len({p['point_id'] for p in points}) != 25:
        raise ValueError('Unexpected size of temperature scan')
    x, y, dx, dy = [], [], [], []
    for point, pair in zip(points, plotted, strict=True):
        shots = [r for r in readings if r['point_id'] == point['point_id']]
        def average(when):
            values = [float(r['temperature_mean_C']) for r in shots if r['temperature_label'] == when]
            if len(values) != 2:
                raise ValueError('Expected two readings before and two after each measurement')
            return statistics.mean(values)
        before, after = average('pre'), average('post')
        x.append((before + after) / 2)
        dx.append(abs(before - after))
        y.append((float(point['echo_frequency_hz']) + float(point['mw_f_lo_hz'])
                  - float(point['f_0_hz'])) / 1000)
        dy.append(sum(float(point['nv_frequency_ci95_' + side + '_error_khz'])
                      for side in ('lower', 'upper')) / (2 * statistics.NormalDist().inv_cdf(.975)))
        if (abs(x[-1] - float(pair['temperature_C'])) > 1e-8 or
                abs(y[-1] - float(pair['frequency_shift_kHz'])) > .001):
            raise ValueError('Figure and measurements disagree at ' + point['point_id'])
    gain = json.loads(archive.read('supporting/calibration/calibration_fit.json'))[
        'relative_common_gain_uncertainty']
    return x, y, dx, dy, gain


if __name__ == '__main__':
    if len(sys.argv) > 1:
        data = Path(sys.argv[1])
    else:
        with urlopen(Request(SOURCE, headers={'User-Agent': 'AIWorks-research/1.0'}), timeout=30) as response:
            data = io.BytesIO(response.read())
    with ZipFile(data) as archive:
        x, y, dx, dy, gain = read_points(archive)
    print(f'{len(x)} points, {min(x):.2f} to {max(x):.2f} °C')
    m, half = fit(x, y, dx, dy, gain)
    print(f'{m:.4f} ± {half:.4f} kHz/°C (95% interval)')
