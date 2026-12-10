from agent_eval.models import AgentResult
from agent_eval.pricing import estimate_cost_usd
from agent_eval.scoring import score_case

def test_final_answer_assertion_catches_wrong_currency_conversion():
    case={
        "expected_behavior":"return_order_O101",
        "expected_tools":["get_order"],
        "category":"tool_use",
        "answer_assertions":{
            "must_contain":["O101"],
            "must_contain_any":[["12,500","12500"]],
            "must_not_contain":["$125","$125.00"],
        },
    }
    result=AgentResult("$125.00 for order O101","return_order_O101",[{"tool":"get_order"}])
    score=score_case(case,result)
    assert not score.passed
    assert not score.final_answer_ok
    assert "E11" in score.failure_codes

def test_luna_cost_estimate_uses_explicit_standard_rates():
    cost=estimate_cost_usd("gpt-5.6-luna",1_000_000,1_000_000)
    assert cost["input_cost_usd"] == 0.20
    assert cost["output_cost_usd"] == 1.20
    assert cost["estimated_cost_usd"] == 1.40
