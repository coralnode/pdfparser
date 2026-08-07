"""Command-line interface for pdfparser."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from pdfparser import __version__
from pdfparser.parser import PdfParserError, extract_metadata, extract_text_per_page, parse


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pdfparser",
        description="Extract text and metadata from PDF files.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    sub = parser.add_subparsers(dest="command", required=True)

    p_text = sub.add_parser("extract", help="Extract text from a PDF.")
    p_text.add_argument("pdf", help="Path to the PDF file.")
    p_text.add_argument(
        "--page",
        type=int,
        default=None,
        help="Only extract a single 1-based page number.",
    )

    p_meta = sub.add_parser("metadata", help="Print PDF metadata as JSON.")
    p_meta.add_argument("pdf", help="Path to the PDF file.")

    p_info = sub.add_parser("info", help="Print a summary of the PDF as JSON.")
    p_info.add_argument("pdf", help="Path to the PDF file.")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "extract":
            pages = extract_text_per_page(args.pdf)
            if args.page is not None:
                if args.page < 1 or args.page > len(pages):
                    print(
                        f"error: page {args.page} out of range (1-{len(pages)})",
                        file=sys.stderr,
                    )
                    return 2
                print(pages[args.page - 1])
            else:
                print("\f".join(pages))
            return 0

        if args.command == "metadata":
            print(json.dumps(extract_metadata(args.pdf), indent=2, sort_keys=True))
            return 0

        if args.command == "info":
            doc = parse(args.pdf)
            summary = {
                "path": str(doc.path),
                "page_count": doc.page_count,
                "characters": len(doc.text),
                "metadata": doc.metadata,
            }
            print(json.dumps(summary, indent=2, sort_keys=True))
            return 0
    except PdfParserError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    parser.error("unknown command")  # pragma: no cover - argparse guards this
    return 2


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
