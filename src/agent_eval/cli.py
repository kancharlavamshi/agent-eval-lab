from pathlib import Path
from .mock_provider import ReferenceMockProvider
from .runner import EvaluationRunner, save_report

def main():
    root=Path(__file__).resolve().parents[2]
    report=EvaluationRunner(ReferenceMockProvider()).run()
    out=save_report(report, root/"results"/"reference_mock_run.json")
    r=report["run"]
    print(f'{r["provider"]}: {r["passed"]}/{r["total"]} passed ({r["pass_rate"]}%)')
    print(f"Report: {out}")

if __name__ == "__main__": main()
