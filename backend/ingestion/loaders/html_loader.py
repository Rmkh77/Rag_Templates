"""
HTML Loader

Extracts visible text from HTML.
"""

import os

from bs4 import BeautifulSoup

from ingestion.schema import ParsedDocument
from ingestion.loaders.base_loader import BaseLoader


class HTMLLoader(BaseLoader):

    def load(self, file_path: str) -> ParsedDocument:

        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        soup = BeautifulSoup(html, "html.parser")

        content = soup.get_text(separator="\n")

        return ParsedDocument(
            content=content,
            file_name=os.path.basename(file_path),
            file_path=file_path,
            file_type="HTML",
            extension=".html",
            metadata={
                "title": soup.title.string if soup.title else None
            }
        )