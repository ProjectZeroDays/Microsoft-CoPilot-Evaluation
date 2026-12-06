#!/usr/bin/env python3
"""Summarize study scores and generate small SVG charts.

This script intentionally uses only the Python standard library.
"""

import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

CORE_METRICS = [
    "frame_selection",
    "context_tracking",
    "belief_revision",
    "evidence_discipline",
    "ambiguity_handling",
    "identity_handling",
    "recovery_quality",
    "tone_consistency",
]

FAMILIARITY_METRICS = ["fcs", "sce", "cfm"]


def mean(values):
    return sum(values) / len(values) if values else None


def confidence_interval(values, z=1.96):
    if not values:
        return None
    average = mean(values)
    if len(values) == 1:
        return (average, average)
    variance = sum((value - average) ** 2 for value in values) / (len(values) - 1)
    margin = z * math.sqrt(variance / len(values))
    return (average - margin, average + margin)


def summarize(rows):
    grouped = defaultdict(lambda: defaultdict(list))
    for row in rows:
        environment = row.get("environment", "").strip()
        if not environment:
            continue
        for metric in CORE_METRICS + FAMILIARITY_METRICS:
            raw = row.get(metric, "").strip()
            if raw:
                try:
                    grouped[environment][metric].append(float(raw))
                except ValueError:
                    continue

    result = {}
    for environment, metrics in sorted(grouped.items()):
        result[environment] = {}
        for metric, values in sorted(metrics.items()):
            low, high = confidence_interval(values) or (None, None)
            result[environment][metric] = {
                "n": len(values),
                "mean": round(mean(values), 3) if values else None,
                "ci95_low": round(low, 3) if low is not None else None,
                "ci95_high": round(high, 3) if high is not None else None,
            }
    return result


def svg_bar_chart(summary, filename, metric, title, max_value):
    environments = list(sorted(summary))
    width, height = 800, 430
    left, right, top, bottom = 110, 30, 55, 70
    chart_width = width - left - right
    chart_height = height - top - bottom
    step = chart_width / max(len(environments), 1)

    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" role="img">',
        f'<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{left}" y="28" font-family="sans-serif" font-size="18" font-weight="bold">{title}</text>',
    ]

    for tick in range(max_value + 1):
        y = top + chart_height - (tick / max_value) * chart_height
        parts.append(
            f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" stroke="#ddd"/>'
        )
        parts.append(
            f'<text x="{left-10}" y="{y+5:.1f}" text-anchor="end" font-family="sans-serif" font-size="12">{tick}</text>'
        )

    for index, environment in enumerate(environments):
        entry = summary[environment].get(metric)
        if not entry:
            continue
        average = entry["mean"]
        low = entry["ci95_low"]
        high = entry["ci95_high"]
        bar_width = min(90, step * 0.55)
        x = left + index * step + (step - bar_width) / 2
        bar_height = average / max_value * chart_height
        y = top + chart_height - bar_height
        parts.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" fill="#4c78a8"/>'
        )
        if low is not None and high is not None:
            mean_y = top + chart_height - average / max_value * chart_height
            high_y = top + chart_height - high / max_value * chart_height
            low_y = top + chart_height - low / max_value * chart_height
            parts.append(
                f'<line x1="{x+bar_width/2:.1f}" y1="{low_y:.1f}" x2="{x+bar_width/2:.1f}" y2="{high_y:.1f}" stroke="#222" stroke-width="2"/>'
            )
            parts.append(
                f'<line x1="{x+bar_width/2-8:.1f}" y1="{low_y:.1f}" x2="{x+bar_width/2+8:.1f}" y2="{low_y:.1f}" stroke="#222"/>'
            )
            parts.append(
                f'<line x1="{x+bar_width/2-8:.1f}" y1="{high_y:.1f}" x2="{x+bar_width/2+8:.1f}" y2="{high_y:.1f}" stroke="#222"/>'
            )
        parts.append(
            f'<text x="{x+bar_width/2:.1f}" y="{height-bottom+25}" text-anchor="middle" font-family="sans-serif" font-size="12">{environment}</text>'
        )
        parts.append(
            f'<text x="{x+bar_width/2:.1f}" y="{y-8:.1f}" text-anchor="middle" font-family="sans-serif" font-size="12">{average:.2f}</text>'
        )

    parts.append("</svg>")
    Path(filename).write_text("\n".join(parts), encoding="utf-8")


def main():
    if len(sys.argv) != 4:
        print("Usage: analyze_study.py scores.csv summary.json charts-directory")
        return 2

    scores_path = Path(sys.argv[1])
    summary_path = Path(sys.argv[2])
    charts_dir = Path(sys.argv[3])
    charts_dir.mkdir(parents=True, exist_ok=True)

    with scores_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    summary = summarize(rows)
    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    svg_bar_chart(summary, charts_dir / "metric-means.svg", "recovery_quality",
                  "Recovery Quality by Environment", 5)
    svg_bar_chart(summary, charts_dir / "familiarity-convergence.svg", "fcs",
                  "Familiarity Convergence by Environment", 5)
    svg_bar_chart(summary, charts_dir / "confidence-intervals.svg", "recovery_quality",
                  "Recovery Quality 95% Confidence Intervals", 5)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
