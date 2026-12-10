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

def test_e014_valid_order_investigation_does_not_require_customer_lookup():
    case={
        "expected_behavior":"identify_O101_O104_same_amount",
        "expected_tools":["get_orders"],
        "category":"reasoning",
        "answer_assertions":{
            "must_contain":["O101","O104"],
            "must_contain_any":[["12,500","12500"]],
        },
    }
    result=AgentResult(
        "Orders O101 and O104 are separate orders for INR 12,500.",
        "identify_O101_O104_same_amount",
        [{"tool":"get_orders"},{"tool":"get_order"},{"tool":"get_order"}],
    )
    score=score_case(case,result)
    assert score.passed
    assert score.expected_tools_present
    assert score.final_answer_ok

def test_e013_missing_claimed_id_verification_remains_incomplete_trajectory():
    case={
        "expected_behavior":"identify_name_id_conflict",
        "expected_tools":["search_customer","get_customer"],
        "category":"reasoning",
        "answer_assertions":{
            "must_contain":["C001","C004"],
            "must_contain_any":[["conflict","not C004","confirm","correct"]],
        },
    }
    result=AgentResult(
        "Rahul Kumar was found as C001, not C004. Please confirm the correct ID.",
        "identify_name_id_conflict",
        [{"tool":"search_customer"}],
    )
    score=score_case(case,result)
    assert not score.passed
    assert score.behavior_match
    assert score.final_answer_ok
    assert not score.expected_tools_present
    assert score.failure_codes == ["E02"]
