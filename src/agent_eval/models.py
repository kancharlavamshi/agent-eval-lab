from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Protocol

@dataclass
class AgentResult:
    final_answer: str
    behavior: str
    trace: list[dict[str, Any]] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

class AgentProvider(Protocol):
    name: str
    def run(self, prompt: str, env: Any, case: dict[str, Any]) -> AgentResult: ...
