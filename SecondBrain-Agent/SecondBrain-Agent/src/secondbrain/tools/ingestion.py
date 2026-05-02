from __future__ import annotations
from pathlib import Path
from secondbrain.schema import KnowledgeDocument

def load_markdown_folder(folder: str) -> list[KnowledgeDocument]:
    root = Path(folder)
    docs: list[KnowledgeDocument] = []
    for path in sorted(root.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = path.stem.replace("-", " ").title()
        docs.append(KnowledgeDocument(id=str(abs(hash(path.as_posix()))), title=title, content=text, source="obsidian", path=str(path)))
    return docs
