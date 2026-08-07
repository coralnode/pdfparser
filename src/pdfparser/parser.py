"""Core PDF parsing helpers built on top of :mod:`pypdf`."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Union

from pypdf import PdfReader
from pypdf.errors import PdfReadError

PathLike = Union[str, Path]


class PdfParserError(Exception):
    """Raised when a PDF cannot be opened or parsed."""


@dataclass
class PdfDocument:
    """A parsed representation of a PDF file."""

    path: Path
    page_count: int
    metadata: Dict[str, str] = field(default_factory=dict)
    pages: List[str] = field(default_factory=list)

    @property
    def text(self) -> str:
        """Full document text with pages separated by form feeds."""
        return "\f".join(self.pages)


def _open_reader(path: PathLike) -> PdfReader:
    pdf_path = Path(path)
    if not pdf_path.exists():
        raise PdfParserError(f"No such file: {pdf_path}")
    try:
        return PdfReader(str(pdf_path))
    except (PdfReadError, OSError, ValueError) as exc:  # pragma: no cover - defensive
        raise PdfParserError(f"Could not read PDF {pdf_path}: {exc}") from exc


def extract_text_per_page(path: PathLike) -> List[str]:
    """Return the extracted text of each page as a list of strings."""
    reader = _open_reader(path)
    return [(page.extract_text() or "").strip() for page in reader.pages]


def extract_text(path: PathLike) -> str:
    """Return the full text of a PDF, with pages separated by form feeds."""
    return "\f".join(extract_text_per_page(path))


def extract_metadata(path: PathLike) -> Dict[str, str]:
    """Return document metadata (title, author, etc.) as plain strings."""
    reader = _open_reader(path)
    meta = reader.metadata or {}
    result: Dict[str, str] = {}
    for key, value in meta.items():
        clean_key = key[1:] if isinstance(key, str) and key.startswith("/") else str(key)
        result[clean_key] = "" if value is None else str(value)
    return result


def parse(path: PathLike) -> PdfDocument:
    """Parse a PDF into a :class:`PdfDocument` with text and metadata."""
    reader = _open_reader(path)
    pages = [(page.extract_text() or "").strip() for page in reader.pages]
    return PdfDocument(
        path=Path(path),
        page_count=len(reader.pages),
        metadata=extract_metadata(path),
        pages=pages,
    )
