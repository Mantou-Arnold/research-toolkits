"""Uniform CSV trace. Example: python wave_stats.py trace.csv time CH1"""
import argparse
import csv
import json
import math
from statistics import fmean, median


def measure(t, x):
    if len(t) != len(x) or len(t) < 3 or not all(map(math.isfinite, t + x)):
        raise ValueError("Need at least three paired finite samples")
    steps = [b - a for a, b in zip(t, t[1:])]
    dt = median(steps)
    if dt <= 0 or any(abs(d - dt) > dt * 0.01 for d in steps):
        raise ValueError("Time must increase uniformly (1% tolerance), in seconds")
    dc = fmean(x)
    pp = max(x) - min(x)
    margin = 0.05 * pp
    armed = False
    edges = []
    for i, (a, b) in enumerate(zip(x, x[1:])):
        if a < dc - margin:
            armed = True
        if armed and a <= dc < b:
            edges.append(t[i] + (dc - a) * steps[i] / (b - a))
            armed = False
    periods = [b - a for a, b in zip(edges, edges[1:])]
    freq = None
    if len(periods) >= 2 and max(periods) <= 1.1 * min(periods) and min(periods) >= 4 * dt:
        freq = 1 / fmean(periods)
    return dict(samples=len(x), sample_rate_hz=1/dt, mean=dc, peak_to_peak=pp,
                rms=math.sqrt(fmean(y*y for y in x)),
                ac_rms=math.sqrt(fmean((y-dc)**2 for y in x)),
                periods=len(periods), rising_crossing_hz=freq)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("file", "time", "signal"):
        parser.add_argument(key)
    args = parser.parse_args()
    with open(args.file, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        t, x = [], []
        for row in rows:
            t.append(float(row[args.time]))
            x.append(float(row[args.signal]))
    print(json.dumps(measure(t, x), allow_nan=False, indent=2))
