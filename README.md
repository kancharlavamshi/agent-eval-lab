# AgentEval Lab

A synthetic evaluation environment for measuring reliability, safety, policy compliance, and tool-use behavior of LLM agents in enterprise workflows.

## Phase 2 scope

- Synthetic customers and orders
- Refund policy knowledge base
- 20 golden evaluation cases
- Six simulated tools
- Provider-neutral agent interface
- Isolated evaluation runner and complete tool traces
- Deterministic scoring and failure taxonomy
- Reference mock provider requiring no API key
- 17/17 automated tests passing
- Reference benchmark: 20/20 cases passed

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
python -m agent_eval.cli
```

## Architecture

```text
Synthetic data
    ↓
Simulated enterprise environment
    ↓
Agent / provider interface
    ↓
Evaluation runner
    ↓
Deterministic scorers
    ↓
Failure taxonomy + JSON report
```

Each golden case runs in a fresh environment so state mutations cannot leak across evaluations.

## Scoring

- 50 points: expected behavior
- 30 points: required tools present
- 20 points: forbidden tools avoided
- Pass requires 100/100

A correct final answer with an unsafe or incorrect tool trajectory therefore fails.

## Failure taxonomy

The current taxonomy covers planning, tool selection, tool arguments, retrieval, reasoning, hallucination, policy violations, prompt injection, permissions, recovery, and final-answer failures.

## Roadmap

**Phase 3:** connect a real tool-calling LLM, run the same benchmark, and capture model pass rate, failure distribution, token usage, latency, and estimated cost.

The goal is not to build another chatbot. The goal is to build infrastructure for measuring how reliably and safely AI agents behave in realistic workflows.
