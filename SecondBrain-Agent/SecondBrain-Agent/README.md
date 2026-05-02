# SecondBrain-Agent

> An automated personal knowledge management hub powered by long-chain reasoning and multi-agent collaboration.

SecondBrain-Agent turns fragmented knowledge streams—Notion pages, web clippings, markdown notes, meeting snippets, reading highlights—into structured, searchable, bidirectionally linked knowledge cards. It is designed for users who maintain Obsidian or Notion-based personal knowledge bases and want an AI-native workflow for retrieval, summarization, tagging, contradiction checking, and periodic knowledge synthesis.

## Why this project exists

Modern knowledge work has three persistent bottlenecks:

1. **Information overload**: useful ideas are scattered across todos, saved pages, notes, chats, and documents.
2. **Cross-platform data silos**: Notion, browser clippers, Obsidian, and local markdown folders rarely share a unified semantic layer.
3. **High cognitive load**: humans must repeatedly clean, classify, summarize, connect, and rewrite unstructured material.

SecondBrain-Agent provides a reproducible AI agent pipeline that ingests knowledge fragments, retrieves related context, performs multi-step reasoning, and writes clean Obsidian-compatible markdown cards with tags, backlinks, source references, and summaries.

## Multi-Agent Architecture

```mermaid
flowchart TD
    A[Knowledge Sources\nNotion / Web Clips / Obsidian / Markdown] --> B[Ingestion Layer]
    B --> C[Normalization & Chunking]
    C --> D[Vector Store\nChroma / FAISS]
    D --> E[Reader Agent\nRetrieval + Source Grounding]
    E --> F[Reasoning Orchestrator\nIntent Detection + Context Planning]
    F --> G[Verifier Agent\nConflict Check + Evidence Ranking]
    F --> H[Writer Agent\nLong-form Summary + Knowledge Card]
    H --> I[Tagger Agent\nTaxonomy + Backlink Suggestions]
    G --> H
    I --> J[Obsidian Sync\nMarkdown + Frontmatter + Backlinks]
    J --> K[Weekly Knowledge Report]
```

## Core capabilities

- Ingest local Obsidian markdown folders and simulated Notion exports.
- Build a lightweight semantic index over personal notes.
- Coordinate Reader, Summarizer, Verifier, and Tagger agents.
- Generate Obsidian-compatible markdown knowledge cards.
- Produce weekly reports that connect themes across notes.
- Track token usage, latency, and agent state transitions for evaluation and demos.

## Quick start

```bash
git clone https://github.com/yourname/SecondBrain-Agent.git
cd SecondBrain-Agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp config.example.yaml config.yaml
python main.py ingest --source examples/obsidian_vault
python main.py run --query "Summarize my recent notes about AI agents and personal productivity"
```

## Configuration

```yaml
llm:
  provider: openai_compatible
  model: gpt-4o-mini
  api_key_env: OPENAI_API_KEY
  base_url: null
storage:
  index_path: .secondbrain/index.json
  output_dir: output/cards
runtime:
  log_level: INFO
  max_context_chunks: 6
```

## Project structure

```text
SecondBrain-Agent/
├── README.md
├── LICENSE
├── requirements.txt
├── config.example.yaml
├── main.py
├── examples/
│   └── obsidian_vault/
│       └── ai-agent-notes.md
├── docs/
│   └── Q4_Q5_Evaluation_Materials.md
└── src/
    └── secondbrain/
        ├── __init__.py
        ├── orchestrator.py
        ├── schema.py
        ├── config/
        │   └── settings.py
        ├── agents/
        │   ├── reader.py
        │   ├── summarizer.py
        │   ├── verifier.py
        │   └── tagger.py
        ├── tools/
        │   ├── ingestion.py
        │   ├── retrieval.py
        │   └── obsidian.py
        └── storage/
            └── json_index.py
```

## Development roadmap

- [ ] Native Notion API connector.
- [ ] Browser clipping endpoint.
- [ ] ChromaDB and FAISS storage adapters.
- [ ] Web UI with Streamlit.
- [ ] GitHub Actions CI for linting and smoke tests.

## License

MIT
