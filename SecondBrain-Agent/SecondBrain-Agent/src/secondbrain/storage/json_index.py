from __future__ import annotations
import json
from pathlib import Path
from secondbrain.schema import KnowledgeDocument, RetrievedContext

class JsonKnowledgeIndex:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, docs: list[KnowledgeDocument]) -> None:
        payload = [doc.__dict__ for doc in docs]
        self.path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    def read(self) -> list[KnowledgeDocument]:
        if not self.path.exists():
            return []
        return [KnowledgeDocument(**item) for item in json.loads(self.path.read_text(encoding="utf-8"))]

    def search(self, query: str, limit: int = 6) -> list[RetrievedContext]:
        terms = [t.lower() for t in query.split() if len(t) > 2]
        results: list[RetrievedContext] = []
        for doc in self.read():
            body = doc.content.lower()
            score = sum(body.count(t) for t in terms) + sum(doc.title.lower().count(t) * 2 for t in terms)
            if score > 0:
                snippet = doc.content[:420].replace("\n", " ")
                results.append(RetrievedContext(doc.id, doc.title, snippet, float(score), doc.source))
        return sorted(results, key=lambda x: x.score, reverse=True)[:limit]
