"""pdfparser: extract text and metadata from PDF files."""

from pdfparser.parser import (
    PdfDocument,
    PdfParserError,
    extract_metadata,
    extract_text,
    extract_text_per_page,
)

__all__ = [
    "PdfDocument",
    "PdfParserError",
    "extract_metadata",
    "extract_text",
    "extract_text_per_page",
]

__version__ = "0.1.0"
