"""Shared pytest fixtures, including a generated sample PDF."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pytest
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

PAGE_ONE_TEXT = "Hello from pdfparser page one."
PAGE_TWO_TEXT = "This is the second page of the sample document."


@dataclass
class SamplePdf:
    path: Path
    page_one: str
    page_two: str
    title: str
    author: str


@pytest.fixture(scope="session")
def sample_pdf(tmp_path_factory: pytest.TempPathFactory) -> SamplePdf:
    """Create a deterministic two-page PDF with known text and metadata."""
    pdf_path = tmp_path_factory.mktemp("pdfs") / "sample.pdf"
    title = "Sample Document"
    author = "pdfparser tests"

    c = canvas.Canvas(str(pdf_path), pagesize=letter)
    c.setTitle(title)
    c.setAuthor(author)
    c.setSubject("Testing")

    c.drawString(72, 720, PAGE_ONE_TEXT)
    c.showPage()
    c.drawString(72, 720, PAGE_TWO_TEXT)
    c.showPage()
    c.save()

    return SamplePdf(
        path=pdf_path,
        page_one=PAGE_ONE_TEXT,
        page_two=PAGE_TWO_TEXT,
        title=title,
        author=author,
    )
