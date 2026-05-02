from __future__ import annotations
from pathlib import Path
from secondbrain.storage.json_index import JsonKnowledgeIndex
from secondbrain.schema import RetrievedContext

def retrieve_context(index_path: Path, query: str, limit: int) -> list[RetrievedContext]:
    return JsonKnowledgeIndex(index_path).search(query=query, limit=limit)
