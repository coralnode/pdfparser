"""Tests for the pdfparser library and CLI."""

from __future__ import annotations

import json

import pytest

from pdfparser import extract_metadata, extract_text, extract_text_per_page
from pdfparser.cli import main
from pdfparser.parser import PdfParserError, parse


def test_extract_text_per_page(sample_pdf) -> None:
    pages = extract_text_per_page(sample_pdf.path)
    assert len(pages) == 2
    assert sample_pdf.page_one in pages[0]
    assert sample_pdf.page_two in pages[1]


def test_extract_text_joins_pages(sample_pdf) -> None:
    text = extract_text(sample_pdf.path)
    assert sample_pdf.page_one in text
    assert sample_pdf.page_two in text
    assert "\f" in text


def test_extract_metadata(sample_pdf) -> None:
    meta = extract_metadata(sample_pdf.path)
    assert meta.get("Title") == sample_pdf.title
    assert meta.get("Author") == sample_pdf.author


def test_parse_document(sample_pdf) -> None:
    doc = parse(sample_pdf.path)
    assert doc.page_count == 2
    assert doc.metadata.get("Title") == sample_pdf.title
    assert sample_pdf.page_one in doc.text


def test_missing_file_raises() -> None:
    with pytest.raises(PdfParserError):
        extract_text("does-not-exist.pdf")


def test_cli_extract(sample_pdf, capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["extract", str(sample_pdf.path)])
    out = capsys.readouterr().out
    assert exit_code == 0
    assert sample_pdf.page_one in out
    assert sample_pdf.page_two in out


def test_cli_extract_single_page(sample_pdf, capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["extract", str(sample_pdf.path), "--page", "2"])
    out = capsys.readouterr().out
    assert exit_code == 0
    assert sample_pdf.page_two in out
    assert sample_pdf.page_one not in out


def test_cli_extract_page_out_of_range(sample_pdf, capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["extract", str(sample_pdf.path), "--page", "99"])
    err = capsys.readouterr().err
    assert exit_code == 2
    assert "out of range" in err


def test_cli_metadata(sample_pdf, capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["metadata", str(sample_pdf.path)])
    out = capsys.readouterr().out
    assert exit_code == 0
    data = json.loads(out)
    assert data["Title"] == sample_pdf.title


def test_cli_info(sample_pdf, capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["info", str(sample_pdf.path)])
    out = capsys.readouterr().out
    assert exit_code == 0
    data = json.loads(out)
    assert data["page_count"] == 2
    assert data["characters"] > 0


def test_cli_missing_file_returns_error(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["extract", "does-not-exist.pdf"])
    err = capsys.readouterr().err
    assert exit_code == 1
    assert "error" in err
