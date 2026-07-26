"""
Markdown Loader

Parses Markdown files into ParsedDocument.
"""

import os

from ingestion.schema import ParsedDocument
from ingestion.loaders.base_loader import BaseLoader


class MarkdownLoader(BaseLoader):

    def load(self, file_path: str) -> ParsedDocument:

        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        return ParsedDocument(
            content=content,
            file_name=os.path.basename(file_path),
            file_path=file_path,
            file_type="Markdown",
            extension=".md",
            metadata={}
        )