from __future__ import annotations
import json
from pathlib import Path

SAFE_METADATA = {"model", "input_tokens", "output_tokens", "total_tokens", "input_cost_usd", "output_cost_usd", "estimated_cost_usd"}

def sanitize_report(report: dict) -> dict:
    """Return dashboard-safe benchmark data. Credentials are never part of evaluator reports."""
    rows=[]
    for row in report.get("results", []):
        clean=dict(row)
        metadata=row.get("metadata") or {}
        clean["metadata"]={k: metadata.get(k) for k in SAFE_METADATA if k in metadata}
        rows.append(clean)
    run=dict(report.get("run", {}))
    return {"run": run, "results": rows}

def export_dashboard_report(source: str | Path, destination: str | Path) -> Path:
    source=Path(source); destination=Path(destination)
    report=json.loads(source.read_text(encoding="utf-8"))
    clean=sanitize_report(report)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(clean, indent=2), encoding="utf-8")
    return destination
