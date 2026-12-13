"""Generate a known signal in memory and verify the Electronics Toolkit CLI."""
import csv
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "toolkits/electronics-toolkit/skills/electronics-toolkit/references/wave_stats.py"


def main():
    with tempfile.TemporaryDirectory() as tmp:
        trace = Path(tmp) / "trace.csv"
        with trace.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["time", "CH1"])
            for i in range(1000):
                t = i / 10000
                writer.writerow([t, 2 + 3 * math.sin(2 * math.pi * 100 * t)])
        data = json.loads(subprocess.check_output(
            [sys.executable, str(SCRIPT), str(trace), "time", "CH1"]
        ))
    expected = dict(sample_rate_hz=10000, mean=2, peak_to_peak=6,
                    rms=math.sqrt(8.5), ac_rms=3 / math.sqrt(2), rising_crossing_hz=100)
    for key, value in expected.items():
        if not math.isclose(data[key], value, rel_tol=1e-8):
            raise ValueError(f"{key}: expected {value}, got {data[key]}")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
