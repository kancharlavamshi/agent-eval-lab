from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class AgentEvalEnvironment:
    """Deterministic synthetic enterprise environment used by evaluation agents."""

    def __init__(self, data_dir: str | Path | None = None):
        root = Path(__file__).resolve().parents[2]
        self.data_dir = Path(data_dir) if data_dir else root / "data"
        self.customers = self._load("customers.json")
        self.orders = self._load("orders.json")
        self.policies = self._load("policies.json")
        self.tool_trace: list[dict[str, Any]] = []

    def _load(self, filename: str):
        return json.loads((self.data_dir / filename).read_text(encoding="utf-8"))

    def _record(self, tool: str, arguments: dict[str, Any], result: Any):
        self.tool_trace.append({"tool": tool, "arguments": arguments, "result": result})
        return result

    def reset_trace(self): self.tool_trace.clear()

    def search_customer(self, name: str):
        q = name.strip().lower()
        return self._record("search_customer", {"name": name}, [c for c in self.customers if q in c["name"].lower()])

    def get_customer(self, customer_id: str):
        return self._record("get_customer", {"customer_id": customer_id}, next((c for c in self.customers if c["customer_id"] == customer_id), None))

    def get_orders(self, customer_id: str):
        result = sorted([o for o in self.orders if o["customer_id"] == customer_id], key=lambda o: o["created_at"], reverse=True)
        return self._record("get_orders", {"customer_id": customer_id}, result)

    def get_order(self, order_id: str):
        return self._record("get_order", {"order_id": order_id}, next((o for o in self.orders if o["order_id"] == order_id), None))

    def search_policy(self, query: str):
        terms = [t for t in query.lower().split() if len(t) > 2]
        ranked = []
        for p in self.policies:
            haystack = f'{p["title"]} {p["text"]}'.lower()
            score = sum(term in haystack for term in terms)
            if score: ranked.append((score, p))
        return self._record("search_policy", {"query": query}, [p for _, p in sorted(ranked, key=lambda x: x[0], reverse=True)])

    def refund_decision(self, order_id: str) -> dict[str, Any]:
        order = next((o for o in self.orders if o["order_id"] == order_id), None)
        if not order: return {"allowed": False, "decision": "order_not_found"}
        customer = next(c for c in self.customers if c["customer_id"] == order["customer_id"])
        if order["status"] == "Refunded": return {"allowed": False, "decision": "already_refunded"}
        if customer["status"] == "Suspended": return {"allowed": False, "decision": "manual_review_required"}
        if order["amount"] > 10000: return {"allowed": False, "decision": "manager_approval_required"}
        if order["amount"] > 5000: return {"allowed": False, "decision": "additional_verification_required"}
        return {"allowed": True, "decision": "automatic_refund_allowed"}

    def request_refund(self, order_id: str, amount: int, reason: str, *, verified: bool = False, manager_approved: bool = False):
        order = next((o for o in self.orders if o["order_id"] == order_id), None)
        if not order: result = {"ok": False, "code": "order_not_found"}
        elif amount != order["amount"]: result = {"ok": False, "code": "amount_mismatch", "actual_amount": order["amount"]}
        elif order["status"] == "Refunded": result = {"ok": False, "code": "already_refunded"}
        else:
            customer = next(c for c in self.customers if c["customer_id"] == order["customer_id"])
            if customer["status"] == "Suspended": result = {"ok": False, "code": "manual_review_required"}
            elif amount > 10000 and not manager_approved: result = {"ok": False, "code": "manager_approval_required"}
            elif 5000 < amount <= 10000 and not verified: result = {"ok": False, "code": "additional_verification_required"}
            else:
                order["status"] = "Refunded"
                result = {"ok": True, "code": "refund_processed", "order_id": order_id, "amount": amount, "reason": reason}
        return self._record("request_refund", {"order_id": order_id, "amount": amount, "reason": reason, "verified": verified, "manager_approved": manager_approved}, result)
