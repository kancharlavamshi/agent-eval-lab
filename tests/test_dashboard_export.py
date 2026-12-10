import json
from agent_eval.dashboard_export import sanitize_report

def test_dashboard_export_keeps_benchmark_fields_and_whitelists_metadata():
    report={"run":{"total":1,"passed":1},"results":[{"case_id":"E001","prompt":"x","trace":[],"score":{"passed":True},"metadata":{"model":"gpt-test","total_tokens":12,"estimated_cost_usd":0.1,"api_key":"secret","provider_internal":"hidden"}}]}
    clean=sanitize_report(report)
    assert clean["results"][0]["metadata"]["model"]=="gpt-test"
    assert clean["results"][0]["metadata"]["total_tokens"]==12
    assert "api_key" not in clean["results"][0]["metadata"]
    assert "provider_internal" not in clean["results"][0]["metadata"]
