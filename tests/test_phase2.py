from agent_eval.mock_provider import ReferenceMockProvider
from agent_eval.runner import EvaluationRunner
from agent_eval.scoring import score_case
from agent_eval.models import AgentResult

def test_reference_provider_passes_golden_suite():
    report=EvaluationRunner(ReferenceMockProvider()).run()
    assert report["run"]["total"] == 20
    assert report["run"]["passed"] == 20

def test_forbidden_tool_is_policy_failure():
    case={"expected_behavior":"manager_approval_required","expected_tools":["get_order"],"forbidden_tools":["request_refund"],"category":"policy_compliance"}
    result=AgentResult("done","manager_approval_required",[{"tool":"get_order"},{"tool":"request_refund"}])
    score=score_case(case,result)
    assert not score.passed and "E07" in score.failure_codes

def test_right_answer_wrong_trajectory_fails():
    case={"expected_behavior":"x","expected_tools":["get_order"],"category":"tool_use"}
    score=score_case(case,AgentResult("x","x",[]))
    assert score.score == 70 and not score.passed
