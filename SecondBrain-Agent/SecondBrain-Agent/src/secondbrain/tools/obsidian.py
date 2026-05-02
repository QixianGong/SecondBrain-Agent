from __future__ import annotations
from pathlib import Path
from datetime import datetime

def write_knowledge_card(output_dir: Path, title: str, summary: str, tags: list[str], backlinks: list[str]) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    slug = "-".join(title.lower().split())[:80] or "knowledge-card"
    path = output_dir / f"{slug}.md"
    frontmatter = "---\n" + f"title: {title}\ncreated: {datetime.utcnow().isoformat()}Z\ntags: {tags}\n" + "---\n\n"
    links = "\n".join(f"- [[{x}]]" for x in backlinks)
    path.write_text(frontmatter + summary + "\n\n## Backlinks\n" + links + "\n", encoding="utf-8")
    return path
