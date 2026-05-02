from __future__ import annotations
import re
import time
from secondbrain.schema import AgentResult

class TaggerAgent:
    name = "TaggerAgent"

    def run(self, text: str) -> AgentResult:
        start = time.perf_counter()
        words = re.findall(r"[A-Za-z][A-Za-z-]{3,}", text.lower())
        ranked = sorted(set(words), key=lambda w: (-words.count(w), w))[:5]
        tags = ranked or ["knowledge-management", "agent", "second-brain"]
        return AgentResult(self.name, ",".join(tags), len(text), 24, int((time.perf_counter() - start) * 1000))
