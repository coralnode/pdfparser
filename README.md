# pdfparser

A small, dependency-light Python library and command-line tool for extracting
text and metadata from PDF files. Built on [`pypdf`](https://pypdf.readthedocs.io/).

## Features

- Extract full document text or a single page.
- Read document metadata (title, author, subject, ...).
- Summarize a PDF (page count, character count, metadata) as JSON.
- Usable as a library (`import pdfparser`) or via the `pdfparser` CLI.

## Development setup

The project targets Python 3.10+ and uses a virtual environment.

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install --upgrade pip setuptools wheel
./.venv/bin/pip install -e ".[dev]"
```

In Cloud Agents this is run automatically by the `install` command in
`.cursor/environment.json`, so the `.venv` is already prepared.

## Running the tests

```bash
./.venv/bin/pytest
```

## CLI usage

Activate the environment (`source .venv/bin/activate`) or call the binary
directly at `./.venv/bin/pdfparser`.

```bash
# Print all text
pdfparser extract path/to/file.pdf

# Print only page 2
pdfparser extract path/to/file.pdf --page 2

# Print metadata as JSON
pdfparser metadata path/to/file.pdf

# Print a JSON summary of the document
pdfparser info path/to/file.pdf
```

## Library usage

```python
from pdfparser import extract_text, extract_metadata
from pdfparser.parser import parse

text = extract_text("file.pdf")
meta = extract_metadata("file.pdf")

doc = parse("file.pdf")
print(doc.page_count, doc.metadata)
```
