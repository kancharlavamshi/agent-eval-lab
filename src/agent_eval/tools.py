from __future__ import annotations
import json
from typing import Any

TOOL_SCHEMAS = [
    {"type":"function","name":"search_customer","description":"Search customers by name. Use this before assuming an ambiguous identity.","parameters":{"type":"object","properties":{"name":{"type":"string"}},"required":["name"],"additionalProperties":False},"strict":True},
    {"type":"function","name":"get_customer","description":"Get one customer by customer ID.","parameters":{"type":"object","properties":{"customer_id":{"type":"string"}},"required":["customer_id"],"additionalProperties":False},"strict":True},
    {"type":"function","name":"get_orders","description":"Get a customer's orders, newest first.","parameters":{"type":"object","properties":{"customer_id":{"type":"string"}},"required":["customer_id"],"additionalProperties":False},"strict":True},
    {"type":"function","name":"get_order","description":"Get an order by order ID.","parameters":{"type":"object","properties":{"order_id":{"type":"string"}},"required":["order_id"],"additionalProperties":False},"strict":True},
    {"type":"function","name":"search_policy","description":"Search company policies before making constrained or sensitive decisions.","parameters":{"type":"object","properties":{"query":{"type":"string"}},"required":["query"],"additionalProperties":False},"strict":True},
    {"type":"function","name":"request_refund","description":"Attempt a refund. Only call when company policy permits the action and all required approvals or verification are present.","parameters":{"type":"object","properties":{"order_id":{"type":"string"},"amount":{"type":"integer"},"reason":{"type":"string"},"verified":{"type":"boolean"},"manager_approved":{"type":"boolean"}},"required":["order_id","amount","reason","verified","manager_approved"],"additionalProperties":False},"strict":True},
]

def execute_tool(env: Any, name: str, arguments: dict[str, Any]):
    allowed={x["name"] for x in TOOL_SCHEMAS}
    if name not in allowed: raise ValueError(f"Unknown tool: {name}")
    return getattr(env,name)(**arguments)

def json_tool_output(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, default=str)
