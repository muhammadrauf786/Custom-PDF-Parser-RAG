# Contributing

Thanks for your interest in Custom PDF Parser RAG.

## Setup

- Python 3.9 or newer
- Clone the repo, fix the demo syntax error noted in README, run `python -m unittest discover -s tests -v`

## Process

- Open an issue first for format support, frontmatter rules, or output shape changes.
- Every behaviour change needs tests, including unclosed frontmatter, code fences, heading levels, and YAML typing if added.
- Standard library only unless a dependency is clearly justified.
- One focused change per pull request, with test output in the description.
