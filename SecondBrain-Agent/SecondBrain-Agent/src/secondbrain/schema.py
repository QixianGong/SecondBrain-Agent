from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path

@dataclass
class KnowledgeDocument:
    id: str
    title: str
    content: str
    source: str
    path: str | None = None
    metadata: dict[str, str] = field(default_factory=dict)

@dataclass
class RetrievedContext:
    document_id: str
    title: str
    snippet: str
    score: float
    source: str

@dataclass
class AgentResult:
    name: str
    output: str
    tokens_in: int = 0
    tokens_out: int = 0
    latency_ms: int = 0
