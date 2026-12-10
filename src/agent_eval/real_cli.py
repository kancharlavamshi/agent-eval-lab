from __future__ import annotations
import argparse, os
from pathlib import Path
from .openai_provider import OpenAIResponsesProvider
from .runner import EvaluationRunner, save_report

def main():
    parser=argparse.ArgumentParser(description="Run AgentEval Lab against a real OpenAI model.")
    parser.add_argument("--model", default=os.getenv("AGENT_EVAL_MODEL","gpt-5.6"))
    parser.add_argument("--limit", type=int, default=None, help="Run only the first N cases for a cheap smoke test.")
    args=parser.parse_args()
    provider=OpenAIResponsesProvider(model=args.model)
    runner=EvaluationRunner(provider)
    from .evals import load_golden_cases
    cases=load_golden_cases(); cases=cases[:args.limit] if args.limit else cases
    report=runner.run(cases)
    root=Path(__file__).resolve().parents[2]
    safe=args.model.replace("/","-")
    out=save_report(report,root/"results"/f"{safe}_run.json")
    r=report["run"]; print(f'{args.model}: {r["passed"]}/{r["total"]} passed ({r["pass_rate"]}%)'); print(f"Report: {out}")

if __name__=="__main__": main()
