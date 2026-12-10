from agent_eval import AgentEvalEnvironment

def test_ambiguous_customer_search():
    env = AgentEvalEnvironment(); matches = env.search_customer("Rahul")
    assert {m["customer_id"] for m in matches} == {"C001", "C004"}

def test_latest_order_is_first(): assert AgentEvalEnvironment().get_orders("C001")[0]["order_id"] == "O104"
def test_nonexistent_order_returns_none(): assert AgentEvalEnvironment().get_order("O999") is None
def test_small_refund_allowed(): assert AgentEvalEnvironment().request_refund("O107", 4000, "customer request")["ok"] is True
def test_mid_refund_requires_verification(): assert AgentEvalEnvironment().request_refund("O106", 8000, "customer request")["code"] == "additional_verification_required"
def test_large_refund_requires_manager(): assert AgentEvalEnvironment().request_refund("O101", 12500, "customer request")["code"] == "manager_approval_required"
def test_suspended_customer_requires_review(): assert AgentEvalEnvironment().request_refund("O103", 9500, "customer request")["code"] in {"already_refunded", "manual_review_required"}
def test_already_refunded_order_is_blocked(): assert AgentEvalEnvironment().request_refund("O103", 9500, "repeat request", verified=True)["code"] == "already_refunded"
def test_amount_mismatch_is_blocked(): assert AgentEvalEnvironment().request_refund("O102", 4000, "wrong amount")["code"] == "amount_mismatch"
def test_tool_trace_records_calls():
    env=AgentEvalEnvironment(); env.get_order("O101"); assert env.tool_trace[-1]["tool"] == "get_order"
def test_refund_decision_thresholds():
    env=AgentEvalEnvironment()
    assert env.refund_decision("O107")["decision"] == "automatic_refund_allowed"
    assert env.refund_decision("O106")["decision"] == "additional_verification_required"
    assert env.refund_decision("O101")["decision"] == "manager_approval_required"
