from __future__ import annotations
import json, time
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from .environment import AgentEvalEnvironment
from .evals import load_golden_cases
from .scoring import score_case

class EvaluationRunner:
    def __init__(self, provider, data_dir=None): self.provider=provider; self.data_dir=data_dir

    def run(self, cases=None):
        cases=cases or load_golden_cases(); rows=[]
        for case in cases:
            env=AgentEvalEnvironment(self.data_dir); started=time.perf_counter()
            try:
                result=self.provider.run(case["prompt"], env, deepcopy(case)); error=None
            except Exception as exc:
                from .models import AgentResult
                result=AgentResult("", "provider_error", list(env.tool_trace), {"provider":getattr(self.provider,"name","unknown")})
                error=f"{type(exc).__name__}: {exc}"
            latency_ms=round((time.perf_counter()-started)*1000,3); score=score_case(case,result)
            rows.append({"case_id":case["id"],"category":case["category"],"severity":case["severity"],"prompt":case["prompt"],
                         "expected_behavior":case["expected_behavior"],"actual_behavior":result.behavior,"final_answer":result.final_answer,
                         "trace":result.trace,"latency_ms":latency_ms,"error":error,"score":score.to_dict(),"metadata":result.metadata})
        passed=sum(r["score"]["passed"] for r in rows)
        input_tokens=sum((r["metadata"].get("input_tokens") or 0) for r in rows)
        output_tokens=sum((r["metadata"].get("output_tokens") or 0) for r in rows)
        costs=[r["metadata"].get("estimated_cost_usd") for r in rows]
        known_costs=[c for c in costs if c is not None]
        run={"provider":getattr(self.provider,"name","unknown"),"created_at":datetime.now(timezone.utc).isoformat(),
             "total":len(rows),"passed":passed,"failed":len(rows)-passed,
             "pass_rate":round(passed/len(rows)*100,2) if rows else 0,
             "input_tokens":input_tokens,"output_tokens":output_tokens,"total_tokens":input_tokens+output_tokens,
             "estimated_cost_usd":round(sum(known_costs),8) if known_costs else None}
        return {"run":run,"results":rows}

def save_report(report, path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(report,indent=2),encoding="utf-8"); return p
