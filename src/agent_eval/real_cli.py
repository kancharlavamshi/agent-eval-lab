from __future__ import annotations
import argparse, os
from pathlib import Path
from .openai_provider import OpenAIResponsesProvider
from .runner import EvaluationRunner, save_report

def main():
    parser=argparse.ArgumentParser(description="Run AgentEval Lab against a real OpenAI model.")
    parser.add_argument("--model", default=os.getenv("AGENT_EVAL_MODEL","gpt-5.6"))
    parser.add_argument("--limit", type=int, default=None, help="Run only the first N cases for a cheap smoke test.")
    parser.add_argument("--cases", nargs="+", default=None, metavar="CASE_ID",
                        help="Run only selected golden case IDs, for example: --cases E013 E014")
    args=parser.parse_args()

    provider=OpenAIResponsesProvider(model=args.model)
    runner=EvaluationRunner(provider)
    from .evals import load_golden_cases
    cases=load_golden_cases()

    if args.cases:
        requested=list(dict.fromkeys(args.cases))
        by_id={case["id"]: case for case in cases}
        unknown=[case_id for case_id in requested if case_id not in by_id]
        if unknown:
            parser.error(f"unknown case ID(s): {', '.join(unknown)}")
        cases=[by_id[case_id] for case_id in requested]

    if args.limit:
        cases=cases[:args.limit]

    report=runner.run(cases)
    root=Path(__file__).resolve().parents[2]
    safe=args.model.replace("/","-")
    suffix="_".join(case["id"] for case in cases) if args.cases else "run"
    out=save_report(report,root/"results"/f"{safe}_{suffix}.json")
    r=report["run"]
    print(f'{args.model}: {r["passed"]}/{r["total"]} passed ({r["pass_rate"]}%)')
    print(f"Report: {out}")

if __name__=="__main__": main()
