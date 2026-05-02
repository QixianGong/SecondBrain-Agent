from __future__ import annotations
import logging
from secondbrain.agents.reader import ReaderAgent
from secondbrain.agents.verifier import VerifierAgent
from secondbrain.agents.summarizer import SummarizerAgent
from secondbrain.agents.tagger import TaggerAgent
from secondbrain.config.settings import Settings
from secondbrain.storage.json_index import JsonKnowledgeIndex
from secondbrain.tools.ingestion import load_markdown_folder
from secondbrain.tools.obsidian import write_knowledge_card

log = logging.getLogger("secondbrain")

class SecondBrainOrchestrator:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.index = JsonKnowledgeIndex(settings.index_path)
        self.reader = ReaderAgent()
        self.verifier = VerifierAgent()
        self.summarizer = SummarizerAgent()
        self.tagger = TaggerAgent()

    def ingest(self, source: str) -> int:
        docs = load_markdown_folder(source)
        self.index.write(docs)
        log.info("ingested_documents=%s source=%s", len(docs), source)
        return len(docs)

    def run(self, query: str) -> str:
        contexts = self.index.search(query, limit=self.settings.max_context_chunks)
        log.info("agent=ReaderAgent state=started retrieved_contexts=%s", len(contexts))
        reader = self.reader.run(query, contexts)
        log.info("agent=ReaderAgent state=completed latency_ms=%s tokens_in=%s tokens_out=%s", reader.latency_ms, reader.tokens_in, reader.tokens_out)
        verifier = self.verifier.run(reader.output)
        log.info("agent=VerifierAgent state=completed latency_ms=%s tokens_in=%s tokens_out=%s", verifier.latency_ms, verifier.tokens_in, verifier.tokens_out)
        summary = self.summarizer.run(query, reader.output, verifier.output)
        log.info("agent=SummarizerAgent state=completed latency_ms=%s tokens_in=%s tokens_out=%s", summary.latency_ms, summary.tokens_in, summary.tokens_out)
        tags = self.tagger.run(summary.output)
        log.info("agent=TaggerAgent state=completed latency_ms=%s tags=%s", tags.latency_ms, tags.output)
        card = write_knowledge_card(self.settings.output_dir, query, summary.output, tags.output.split(","), [c.title for c in contexts])
        log.info("obsidian_sync=completed path=%s", card)
        return str(card)
