
import unittest

from text_processor import (
    normalize_text,
    clean_query,
    validate_query
)

from search_engine import (
    search_keyword,
    search_phrase,
    count_occurrences,
    search_documents
)


class TestSearchEngine(unittest.TestCase):

    def setUp(self):
        self.documents = [
            {
                "filename": "sample1.txt",
                "content": "Python supports Python programming."
            },
            {
                "filename": "sample2.txt",
                "content": "Functional programming uses functions."
            },
            {
                "filename": "sample3.docx",
                "content": "PYTHON is useful."
            }
        ]

    def test_normalize_text(self):
        self.assertEqual(
            normalize_text("PYTHON"), "python"
        )

    def test_clean_query(self):
        self.assertEqual(
            clean_query("  Python  "), "Python"
        )

    def test_valid_query(self):
        self.assertTrue(validate_query("Python"))

    def test_empty_query(self):
        self.assertFalse(validate_query("   "))

    def test_keyword_search(self):
        self.assertEqual(
            search_keyword("Python Python Java", "Python"),
            2
        )

    def test_case_insensitive_search(self):
        self.assertEqual(
            search_keyword("Python PYTHON python", "python"),
            3
        )

    def test_complete_word_search(self):
        self.assertEqual(
            search_keyword("cat category cat", "cat"),
            2
        )

    def test_phrase_search(self):
        self.assertEqual(
            search_phrase(
                "Functional programming is useful.",
                "functional programming"
            ),
            1
        )

    def test_no_matches(self):
        self.assertEqual(
            search_keyword("Python programming", "Java"),
            0
        )

    def test_count_occurrences(self):
        self.assertEqual(
            count_occurrences("Python Python", "Python"),
            2
        )

    def test_search_documents(self):
        results = search_documents(
            self.documents, "Python"
        )

        self.assertEqual(len(results), 2)

        self.assertEqual(
            results[0]["occurrences"], 2
        )

        self.assertEqual(
            results[1]["occurrences"], 1
        )

    def test_invalid_search_query(self):
        with self.assertRaises(ValueError):
            search_documents(self.documents, "")

    def test_invalid_search_mode(self):
        with self.assertRaises(ValueError):
            search_documents(
                self.documents, "Python", "invalid"
            )

    def test_multiple_words_in_keyword_mode(self):
        with self.assertRaises(ValueError):
            search_documents(
                self.documents,
                "functional programming",
                "keyword"
            )


if __name__ == "__main__":
    unittest.main()
