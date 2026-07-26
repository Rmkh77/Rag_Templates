"""
Base loader interface.

Every file loader in the framework must inherit from this class.

Example:

PDFLoader(BaseLoader)

DOCXLoader(BaseLoader)

CSVLoader(BaseLoader)

Every loader MUST return ParsedDocument.
"""

from abc import ABC, abstractmethod

from ingestion.schema import ParsedDocument


class BaseLoader(ABC):
    """
    Abstract Base Loader.

    Every loader must implement the load() method.
    """

    @abstractmethod
    def load(self, file_path: str) -> ParsedDocument:
        """
        Parse a file and return a ParsedDocument.

        Args:
            file_path: Path of the file to parse.

        Returns:
            ParsedDocument
        """
        pass