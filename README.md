# Custom PDF Parser RAG: Document Parser for RAG in Python

A small document parser for RAG pipelines in Python, built from scratch with only the standard library. It parses markdown-like text into YAML style frontmatter metadata plus ordered sections split on hash headings, with a General fallback section when a document has no headings. Despite the repository name it does not parse PDF files: there is no PDF library, page extraction, OCR, or table handling. Feed it markdown or already extracted text.

Full write-up: https://muhammadrauf.com/document-parser-rag-python-frontmatter-sections/

## Known issue, read first

As published, `src/document_parser.py` does not run. The demo block opens its sample document with backslash escaped triple quotes, which raises `SyntaxError: unexpected character after line continuation character` at line 73, so importing the module and running the tests fail. Remove the backslashes before the triple quotes on the sample_doc opening and closing lines and the demo and all four tests pass. This was verified on 2026-12-27.

## Features

- Frontmatter extraction: leading `---` block parsed as key value metadata, split on the first colon so URL values survive
- Section parsing: lines with one to six hashes plus a space start a new titled section
- General fallback section for preamble text and headingless documents
- Ordered output: metadata dictionary plus list of title and content pairs, ready for chunking with section citations
- Zero runtime dependencies, Python 3.9 or newer, only `re` and `json`

## Installation

```bash
git clone https://github.com/muhammadrauf786/Custom-PDF-Parser-RAG.git
cd Custom-PDF-Parser-RAG
# Fix the demo syntax error described above first, then:
python src/document_parser.py
python -m unittest discover -s tests -v
```

`requirements.txt` pins pytest for testing. The tests are unittest based and run under either runner.

## Usage

```python
from src.document_parser import DocumentParser

parser = DocumentParser()
with open("guide.md", encoding="utf-8") as f:
    result = parser.parse(f.read())

print(result["metadata"])
for section in result["sections"]:
    print(section["title"], len(section["content"]))
```

Input is a string, not a file path or PDF bytes. Reading, decoding, and error handling belong to the caller.

## Testing

```bash
python -m unittest discover -s tests -v
```

Four tests cover empty input, frontmatter extraction, section splitting, and the no headings fallback. As published they error on import because of the demo syntax error. After removing the stray backslashes in a scratch copy on 2026-12-27, all four passed and nineteen edge cases were probed.

## Limitations

- No PDF parsing despite the name: no pages, OCR, tables, images, or binary handling.
- String input only: no file reading, encoding handling, streaming, or size limit.
- Frontmatter must start on line one. Unclosed frontmatter swallows the whole document and returns zero sections.
- Naive key value frontmatter: no YAML typing, lists booleans and numbers stay strings, nested blocks flatten, duplicate keys overwrite.
- Hash comments inside code fences split sections and tear code blocks apart.
- Heading level is captured then discarded, sections are flat with no hierarchy.
- Setext headings, indented headings, and trailing closing hashes are not handled as markdown specifies.
- No chunking, embedding, or search. Output is metadata plus sections.

For production ingestion, put a real PDF extractor and YAML loader in front, add code fence awareness and heading levels, then chunk inside sections.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Fixing the demo syntax error, unclosed frontmatter data loss, and code fence splitting are clean first contributions, each with tests.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related RAG and AI automation work: https://muhammadrauf.com/ai-solutions/
