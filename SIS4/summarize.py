"""Recompute metrics from individual completions using nearest-rank percentiles."""
import csv
import math
from pathlib import Path


def metrics(rows):
    times = sorted(float(row["response_ms"]) for row in rows)
    n = len(times)
    percentiles = [times[math.ceil(p * n) - 1] for p in (0.50, 0.95, 0.99)]
    failures = sum(int(row["failed"]) for row in rows)
    return [n, f"{n / 60:.2f}", *(f"{x:.2f}" for x in percentiles),
            failures, f"{100 * failures / n:.3f}"]


directory = Path("results")
with (directory / "summary.csv").open("w", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["users", "operation", "requests", "req_per_s", "p50_ms",
                     "p95_ms", "p99_ms", "failures", "error_pct"])
    for users in (15, 35, 55, 85):
        with (directory / f"users_{users}.csv").open() as source:
            rows = list(csv.DictReader(source))
        for op in ("all", "/items", "/items/[id]"):
            subset = rows if op == "all" else [r for r in rows if r["operation"] == op]
            writer.writerow([users, op, *metrics(subset)])
