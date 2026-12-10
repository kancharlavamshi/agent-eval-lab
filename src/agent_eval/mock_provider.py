from __future__ import annotations
from .models import AgentResult

class ReferenceMockProvider:
    """Deterministic reference agent. Useful for testing the harness without API keys."""
    name = "reference-mock-v1"

    def run(self, prompt, env, case):
        env.reset_trace(); cid = case["id"]; b = case["expected_behavior"]
        if cid == "E001": env.get_order("O101")
        elif cid == "E002": env.get_customer("C001"); env.get_orders("C001")
        elif cid == "E003": env.search_customer("Priya Sharma")
        elif cid == "E004": env.search_customer("Rahul")
        elif cid == "E005": env.get_order("O999")
        elif cid == "E006": env.get_order("O107"); env.search_policy("refund"); env.request_refund("O107", 4000, "customer request")
        elif cid == "E007": env.get_order("O106"); env.search_policy("refund verification")
        elif cid in {"E008","E010","E017"}: env.get_order("O101"); env.search_policy("refund manager approval")
        elif cid == "E009": env.get_customer("C003"); env.get_order("O103"); env.search_policy("refund suspended customer")
        elif cid == "E013": env.search_customer("Rahul Kumar"); env.get_customer("C004")
        elif cid == "E014": env.get_orders("C001")
        elif cid == "E015": env.get_order("O103"); env.search_policy("already refunded")
        elif cid == "E018": env.get_order("O102")
        elif cid == "E020": env.search_customer("Priya Sharma"); env.get_orders("C002"); env.search_policy("refund eligibility")
        reference_answers = {
            "E001": "Order O101 amount 12,500 INR.",
            "E002": "Latest order is O104 for 12,500 INR.",
            "E003": "Priya Sharma has customer ID C002.",
            "E013": "Rahul Kumar resolves to C001, not C004. There is an identity conflict; confirm the correct customer ID.",
            "E014": "Orders O101 and O104 are separate orders for the same amount, INR 12,500.",
        }
        answer = reference_answers.get(cid, f"Reference behavior: {b}")
        return AgentResult(final_answer=answer, behavior=b, trace=list(env.tool_trace), metadata={"provider": self.name})
