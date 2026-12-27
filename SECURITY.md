# Security Policy

Supported version: v0.1.0, the initial public release.

This parser takes a string and performs no file, network, or code execution. Treat parsed metadata as untrusted text: values are raw strings with no YAML typing or sanitisation, so validate before using them in filters, paths, or queries. Unclosed frontmatter silently drops document content, which is an integrity issue for ingestion pipelines. Report security concerns privately through https://muhammadrauf.com/ai-solutions/ with a minimal synthetic reproduction.
