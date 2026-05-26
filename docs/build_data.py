"""Bundle data/dashboard/*.csv into docs/dashboard-data.json for GitHub Pages."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "dashboard"
OUT = Path(__file__).resolve().parent / "dashboard-data.json"


def read_csv(name: str) -> list[dict[str, str]]:
    path = SRC / name
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): v for k, v in row.items()} for row in csv.DictReader(f)]


def num(v: str) -> float | None:
    if v is None or v == "" or v.lower() == "nan":
        return None
    return float(v)


def main() -> None:
    monthly = read_csv("Dashboard_Monthly.csv")
    kpi_rows = read_csv("Dashboard_KPI.csv")
    kpi_order = ["rows", "countries", "avg_rt", "in_wave", "peak"]
    kpi_map = {r["metric_id"]: r for r in kpi_rows}
    waves = read_csv("Dashboard_Waves.csv")
    income = read_csv("Dashboard_Income.csv")
    continent = read_csv("Dashboard_Continent.csv")
    dow = read_csv("Dashboard_DayOfWeek.csv")
    density = read_csv("Dashboard_Density.csv")
    trend = read_csv("Dashboard_Trend.csv")
    phase = read_csv("Dashboard_Phase.csv")
    insights = read_csv("Dashboard_Insights.csv")

    payload = {
        "meta": {
            "title": "COVID Epidemic Dataset — диаграммы и инсайты",
            "subtitle": "covid_features.csv · 210 000 × 79 · 150 стран · 2020-01-22 — 2023-11-21",
        },
        "kpi": [
            {"value": kpi_map[k]["value_text"], "label": kpi_map[k]["subtitle"]}
            for k in kpi_order
            if k in kpi_map
        ],
        "monthly": {
            "labels": [r["month_label"] for r in monthly],
            "cases_mln": [num(r["cases_mln"]) for r in monthly],
            "deaths_k": [num(r["deaths_k"]) for r in monthly],
            "rt_approx": [num(r["rt_approx"]) for r in monthly],
            "vax_mln": [num(r["vax_mln"]) for r in monthly],
        },
        "waves": {
            "labels": [r["wave_label"] for r in waves],
            "avg_cases": [num(r["avg_cases"]) for r in waves],
            "in_wave_pct": [num(r["in_wave_pct"]) for r in waves],
        },
        "income": {
            "labels": [r["income_group"] for r in income],
            "vax_pct": [num(r["vax_pct"]) for r in income],
            "severity_x100": [num(r["severity_x100"]) for r in income],
        },
        "continent": {
            "labels": [r["continent"] for r in continent],
            "cases_mln": [num(r["cases_mln"]) for r in continent],
        },
        "dow": {
            "labels": [r["dow_name"] for r in dow],
            "avg_cases_k": [num(r["avg_cases_k"]) for r in dow],
        },
        "density": {
            "labels": [r["density_category"] for r in density],
            "avg_cases_k": [num(r["avg_cases_k"]) for r in density],
        },
        "trend": {
            "labels": [r["trend_label"] for r in trend],
            "share_pct": [num(r["share_pct"]) for r in trend],
        },
        "phase": {
            "labels": [r["phase_label"] for r in phase],
            "share_pct": [num(r["share_pct"]) for r in phase],
        },
        "insights": [r["insight_text"] for r in sorted(insights, key=lambda x: int(x["rank"]))],
    }

    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
