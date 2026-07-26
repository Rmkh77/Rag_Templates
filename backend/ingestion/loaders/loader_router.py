"""
Loader Router

Detects the uploaded file type and automatically
routes it to the correct loader.

The rest of the framework never needs to know
what type of file was uploaded.
"""

import os

from ingestion.loaders.pdf_loader import PDFLoader
from ingestion.loaders.docx_loader import DOCXLoader
from ingestion.loaders.pptx_loader import PPTXLoader
from ingestion.loaders.xlsx_loader import XLSXLoader
from ingestion.loaders.csv_loader import CSVLoader
from ingestion.loaders.txt_loader import TXTLoader
from ingestion.loaders.markdown_loader import MarkdownLoader
from ingestion.loaders.html_loader import HTMLLoader
from ingestion.loaders.xml_loader import XMLLoader
from ingestion.loaders.json_loader import JSONLoader
from ingestion.loaders.image_loader import ImageLoader
from ingestion.loaders.code_loader import CodeLoader


class LoaderRouter:
    """
    Automatically selects the correct loader
    based on the file extension.
    """

    LOADERS = {

        ".pdf": PDFLoader,

        ".docx": DOCXLoader,

        ".pptx": PPTXLoader,

        ".xlsx": XLSXLoader,
        ".xls": XLSXLoader,

        ".csv": CSVLoader,

        ".txt": TXTLoader,

        ".md": MarkdownLoader,
        ".markdown": MarkdownLoader,

        ".html": HTMLLoader,
        ".htm": HTMLLoader,

        ".xml": XMLLoader,

        ".json": JSONLoader,

        ".png": ImageLoader,
        ".jpg": ImageLoader,
        ".jpeg": ImageLoader,
        ".bmp": ImageLoader,
        ".tiff": ImageLoader,
        ".webp": ImageLoader,

        ".py": CodeLoader,
        ".java": CodeLoader,
        ".js": CodeLoader,
        ".ts": CodeLoader,
        ".cpp": CodeLoader,
        ".c": CodeLoader,
        ".cs": CodeLoader,
        ".go": CodeLoader,
        ".rs": CodeLoader,
        ".php": CodeLoader,
        ".rb": CodeLoader,
        ".swift": CodeLoader,
        ".kt": CodeLoader,
        ".scala": CodeLoader,
        ".sql": CodeLoader,
        ".yaml": CodeLoader,
        ".yml": CodeLoader,
        ".tf": CodeLoader,
        ".dockerfile": CodeLoader,

    }

    @classmethod
    def get_loader(cls, file_path: str):

        extension = os.path.splitext(file_path)[1].lower()

        loader_class = cls.LOADERS.get(extension)

        if loader_class is None:
            raise ValueError(
                f"Unsupported file type: {extension}"
            )

        return loader_class()

    @classmethod
    def load(cls, file_path: str):

        loader = cls.get_loader(file_path)

        return loader.load(file_path)