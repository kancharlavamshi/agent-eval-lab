from __future__ import annotations
import argparse
from pathlib import Path
from .dashboard_export import export_dashboard_report

def main():
    parser=argparse.ArgumentParser(description="Export a local evaluation report for the React dashboard.")
    parser.add_argument("report", help="Path to a JSON report under results/.")
    parser.add_argument("--out", default=None, help="Dashboard JSON destination.")
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[2]
    source=Path(args.report)
    if not source.is_absolute():
        source=root/source
    destination=Path(args.out) if args.out else root/"dashboard"/"public"/"benchmark-report.json"
    if not destination.is_absolute():
        destination=root/destination
    out=export_dashboard_report(source,destination)
    print(f"Dashboard report: {out}")

if __name__=="__main__":
    main()
