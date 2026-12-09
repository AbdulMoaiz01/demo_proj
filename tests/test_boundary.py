
import unittest

from search_engine import (
    search_keyword,
    search_phrase,
    search_documents
)

from text_processor import validate_query


class TestBoundary(unittest.TestCase):

    def test_empty_document(self):

        self.assertEqual(
            search_keyword("", "Python"),
            0
        )

    def test_empty_document_collection(self):

        self.assertEqual(
            search_documents([], "Python"),
            []
        )

    def test_empty_query(self):

        self.assertFalse(
            validate_query("")
        )

    def test_whitespace_query(self):

        self.assertFalse(
            validate_query("     ")
        )

    def test_single_character(self):

        self.assertEqual(
            search_keyword("a b a c", "a"),
            2
        )

    def test_long_query(self):

        query = "Python" * 1000

        self.assertEqual(
            search_keyword("Python programming", query),
            0
        )

    def test_special_characters(self):

        self.assertEqual(
            search_phrase("C++ and C++", "C++"),
            2
        )

    def test_repeated_keyword(self):

        text = "Python " * 10000

        self.assertEqual(
            search_keyword(text, "Python"),
            10000
        )


if __name__ == "__main__":
    unittest.main()
