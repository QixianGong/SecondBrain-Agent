from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import yaml

@dataclass
class Settings:
    model: str
    index_path: Path
    output_dir: Path
    max_context_chunks: int

    @classmethod
    def load(cls, path: str = "config.yaml") -> "Settings":
        p = Path(path)
        if not p.exists():
            p = Path("config.example.yaml")
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
        return cls(
            model=data["llm"]["model"],
            index_path=Path(data["storage"]["index_path"]),
            output_dir=Path(data["storage"]["output_dir"]),
            max_context_chunks=int(data["runtime"].get("max_context_chunks", 6)),
        )
