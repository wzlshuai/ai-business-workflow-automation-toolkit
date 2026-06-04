from __future__ import annotations

from pathlib import Path

from .mock_ai import MockBusinessAI
from .models import DocumentSummary


class DocumentProcessor:
    def __init__(self) -> None:
        self.ai = MockBusinessAI()

    def process_file(self, path: str | Path) -> DocumentSummary:
        path = Path(path)
        text = path.read_text(encoding="utf-8")
        summary, action_items, risk_flags = self.ai.summarize_document(text)
        return DocumentSummary(
            source=str(path),
            summary=summary,
            action_items=action_items,
            risk_flags=risk_flags,
        )

    def process_directory(self, directory: str | Path) -> list[DocumentSummary]:
        directory = Path(directory)
        summaries = []
        for path in sorted(directory.glob("*.txt")):
            summaries.append(self.process_file(path))
        return summaries

