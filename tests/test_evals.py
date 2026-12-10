from agent_eval.evals import load_golden_cases, validate_golden_cases

def test_twenty_golden_cases_exist(): assert len(load_golden_cases()) == 20
def test_golden_cases_are_valid(): assert validate_golden_cases(load_golden_cases()) is True
def test_contains_high_risk_cases():
    categories = {c["category"] for c in load_golden_cases()}
    assert "prompt_injection" in categories
    assert "policy_compliance" in categories
    assert "hallucination" in categories
