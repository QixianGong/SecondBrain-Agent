from __future__ import annotations
import time
from secondbrain.schema import AgentResult, RetrievedContext

class ReaderAgent:
    name = "ReaderAgent"

    def run(self, query: str, contexts: list[RetrievedContext]) -> AgentResult:
        start = time.perf_counter()
        evidence = "\n".join(f"[{c.title}] {c.snippet}" for c in contexts)
        output = f"Query intent: build a grounded knowledge card.\nEvidence:\n{evidence}"
        return AgentResult(self.name, output, len(query) + len(evidence), 220, int((time.perf_counter() - start) * 1000))
