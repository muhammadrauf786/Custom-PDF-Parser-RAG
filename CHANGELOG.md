# Changelog

## [0.1.0] - 2026-12-27

Initial public release, published 2026-12-27.

Repository created: 2026-08-02. First commit committer date: 2026-03-27, which predates repository creation and is labelled here for honesty, not as the release date.

### Added

- Document parser for RAG in Python: frontmatter metadata extraction, heading based section splitting, General fallback, zero runtime dependencies
- Four unit tests covering empty input, frontmatter, section splitting, and no headings. As published the module has a SyntaxError in the demo block and tests error on import. After removing the stray backslashes in a scratch copy on 2026-12-27, demo and all four tests passed and nineteen edge cases were probed
- Professional README and community files, with verified limitations including no PDF parsing despite the name, string input only, unclosed frontmatter swallowing the document, naive frontmatter typing, code fence hash splitting, and discarded heading levels
