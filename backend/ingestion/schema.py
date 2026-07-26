"""
Common schema used throughout the ingestion pipeline.

Pipeline

File
    ↓
Loader
    ↓
ParsedDocument
    ↓
Chunker
    ↓
Chunk
    ↓
Embedding
    ↓
Vector Store
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class ParsedDocument:
    """
    Represents a parsed document before chunking.
    """

    # ==========================================================
    # CONTENT
    # ==========================================================

    # Original extracted content
    raw_content: str

    # Cleaned content used for chunking
    content: str

    # ==========================================================
    # FILE INFORMATION
    # ==========================================================

    file_name: str

    file_path: str

    extension: str

    file_type: str

    mime_type: Optional[str] = None

    file_size: Optional[int] = None

    # ==========================================================
    # DOCUMENT METADATA
    # ==========================================================

    page_count: Optional[int] = None

    language: Optional[str] = None

    title: Optional[str] = None

    author: Optional[str] = None

    created_time: Optional[str] = None

    modified_time: Optional[str] = None

    source: str = "local"

    # ==========================================================
    # EXTRA METADATA
    # ==========================================================

    metadata: Dict[str, Any] = field(default_factory=dict)

    tags: Dict[str, Any] = field(default_factory=dict)

    extra_metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Chunk:
    """
    Represents a single chunk generated from a ParsedDocument.
    """

    chunk_id: str

    chunk_index: int

    text: str

    metadata: Dict[str, Any] = field(default_factory=dict)

    embedding: Optional[List[float]] = None