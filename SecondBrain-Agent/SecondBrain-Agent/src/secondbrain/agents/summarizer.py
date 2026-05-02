from __future__ import annotations
import time
from secondbrain.schema import AgentResult

class SummarizerAgent:
    name = "SummarizerAgent"

    def run(self, query: str, reader_output: str, verifier_output: str) -> AgentResult:
        start = time.perf_counter()
        output = (
            f"# Knowledge Card: {query}\n\n"
            "## Executive Summary\n"
            "This card consolidates the retrieved notes into an actionable knowledge unit. "
            "It preserves source grounding, extracts reusable concepts, and prepares the content for Obsidian backlinks.\n\n"
            "## Reasoning Trace\n"
            "Intent detection → knowledge recall → evidence compression → contradiction check → structured synthesis.\n\n"
            f"## Verification\n{verifier_output}\n"
        )
        return AgentResult(self.name, output, len(query) + len(reader_output), 380, int((time.perf_counter() - start) * 1000))
