"""Estimated standard text-token costs in USD per 1M tokens.

Keep this small and explicit: benchmark reports should remain reproducible.
Rates last checked against OpenAI's public model pricing on 2026-12-10.
"""
RATES_PER_MILLION = {
    "gpt-5.6-luna": {"input": 0.20, "output": 1.20},
    "gpt-6-luna": {"input": 0.10, "output": 0.50},
}

def estimate_cost_usd(model: str, input_tokens: int, output_tokens: int) -> dict:
    rates = RATES_PER_MILLION.get(model)
    if not rates:
        return {"input_cost_usd": None, "output_cost_usd": None, "estimated_cost_usd": None}
    input_cost = input_tokens / 1_000_000 * rates["input"]
    output_cost = output_tokens / 1_000_000 * rates["output"]
    return {
        "input_cost_usd": round(input_cost, 8),
        "output_cost_usd": round(output_cost, 8),
        "estimated_cost_usd": round(input_cost + output_cost, 8),
    }
