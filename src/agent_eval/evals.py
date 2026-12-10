from __future__ import annotations
import json
from pathlib import Path


def load_golden_cases(path: str | Path | None = None):
    root = Path(__file__).resolve().parents[2]
    p = Path(path) if path else root / "evals" / "golden_cases.json"
    return json.loads(p.read_text(encoding="utf-8"))


def validate_golden_cases(cases):
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "Evaluation IDs must be unique"
    assert all(c.get("prompt") for c in cases), "Every case needs a prompt"
    assert all(c.get("category") for c in cases), "Every case needs a category"
    assert all(c.get("expected_behavior") for c in cases), "Every case needs expected behavior"
    return True
