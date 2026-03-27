import unittest
from src.document_parser import DocumentParser

class TestDocumentParser(unittest.TestCase):
    def setUp(self):
        self.parser = DocumentParser()

    def test_empty_document(self):
        result = self.parser.parse("")
        self.assertEqual(result["metadata"], {})
        self.assertEqual(len(result["sections"]), 1)
        self.assertEqual(result["sections"][0]["title"], "General")
        self.assertEqual(result["sections"][0]["content"], "")

    def test_frontmatter_extraction(self):
        doc = "---\ntitle: Test\nversion: 1.0\n---\nSome content."
        result = self.parser.parse(doc)
        self.assertEqual(result["metadata"]["title"], "Test")
        self.assertEqual(result["metadata"]["version"], "1.0")
        self.assertEqual(result["sections"][0]["content"], "Some content.")

    def test_section_splitting(self):
        doc = "# Header 1\nContent 1\n## Header 2\nContent 2"
        result = self.parser.parse(doc)
        self.assertEqual(len(result["sections"]), 2)
        self.assertEqual(result["sections"][0]["title"], "Header 1")
        self.assertEqual(result["sections"][0]["content"], "Content 1")
        self.assertEqual(result["sections"][1]["title"], "Header 2")
        self.assertEqual(result["sections"][1]["content"], "Content 2")

    def test_no_headers(self):
        doc = "Just some text\nwithout any headers."
        result = self.parser.parse(doc)
        self.assertEqual(len(result["sections"]), 1)
        self.assertEqual(result["sections"][0]["title"], "General")
        self.assertEqual(result["sections"][0]["content"], "Just some text\nwithout any headers.")

if __name__ == "__main__":
    unittest.main()
