from __future__ import annotations
import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from secondbrain.config.settings import Settings
from secondbrain.orchestrator import SecondBrainOrchestrator

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")

def main() -> None:
    parser = argparse.ArgumentParser(prog="secondbrain")
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest")
    ingest.add_argument("--source", required=True)
    run = sub.add_parser("run")
    run.add_argument("--query", required=True)
    args = parser.parse_args()
    orchestrator = SecondBrainOrchestrator(Settings.load())
    if args.command == "ingest":
        count = orchestrator.ingest(args.source)
        print(f"Ingested {count} documents")
    elif args.command == "run":
        path = orchestrator.run(args.query)
        print(f"Knowledge card generated: {path}")

if __name__ == "__main__":
    main()
