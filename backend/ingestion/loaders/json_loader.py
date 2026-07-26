"""
JSON Loader

Parses JSON files and converts them into readable text.
"""

import json
import os

from ingestion.schema import ParsedDocument
from ingestion.loaders.base_loader import BaseLoader


class JSONLoader(BaseLoader):

    def load(self, file_path: str) -> ParsedDocument:

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        content = json.dumps(
            data,
            indent=2,
            ensure_ascii=False
        )

        return ParsedDocument(
            content=content,
            file_name=os.path.basename(file_path),
            file_path=file_path,
            file_type="JSON",
            extension=".json",
            metadata={}
        )