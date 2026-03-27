# Custom Document Parser for RAG

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a **Custom Document Parser** in Python. In any Retrieval-Augmented Generation (RAG) system, raw documents (PDFs, Markdown, text) need to be parsed into structural metadata and sections before they can be chunked and embedded. This tool performs that role for text-based markdown files, extracting YAML frontmatter and splitting content by headings.

> **White-Hat Educational Disclaimer:** This tool is purely for educational parsing logic demonstration and complies with GitHub's Terms of Service and Community Guidelines.

## Features
- **Frontmatter Extraction:** Detects `---` boundaries and extracts key-value metadata.
- **Section Parsing:** Uses regex to split documents by `#` Markdown headers.
- **Resilient Fallback:** Missing headers fall back to a "General" section.
- **Zero External Dependencies:** Only standard Python libraries are required for core parsing logic.

## Setup
1. Clone the repository.
2. (Optional) Install `pytest` for running tests:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the module to test its output with the included sample text:
```bash
python src/document_parser.py
```

Run tests using:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
