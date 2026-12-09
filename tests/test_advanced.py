

import unittest

from text_processor import (
    extract_keywords,
    validate_boolean_query
)

from search_engine import (
    search_and,
    search_or,
    generate_preview,
    search_documents
)

from result_handler import (
    rank_results,
    format_previews
)


class TestAdvancedSearch(unittest.TestCase):

    def setUp(self):

        self.documents = [
            {
                "filename": "sample1.txt",
                "content": "Python Python Software"
            },
            {
                "filename": "sample2.txt",
                "content": "Python Software Software Software"
            },
            {
                "filename": "sample3.docx",
                "content": "Python Python"
            }
        ]

    def test_extract_keywords(self):

        self.assertEqual(
            extract_keywords(
                "Python AND Software", "AND"
            ),
            ["python", "software"]
        )

    def test_case_insensitive_operator(self):

        self.assertEqual(
            extract_keywords(
                "Python and Software", "AND"
            ),
            ["python", "software"]
        )

    def test_duplicate_keywords(self):

        self.assertEqual(
            extract_keywords(
                "Python AND Python", "AND"
            ),
            ["python"]
        )

    def test_valid_boolean_query(self):

        self.assertTrue(
            validate_boolean_query(
                "Python OR Java", "OR"
            )
        )

    def test_invalid_boolean_query(self):

        self.assertFalse(
            validate_boolean_query(
                "Python AND", "AND"
            )
        )

    def test_mixed_boolean_query(self):

        self.assertFalse(
            validate_boolean_query(
                "Python AND Java OR Software", "AND"
            )
        )

    def test_and_search(self):

        self.assertEqual(
            search_and(
                "Python Python Software",
                ["Python", "Software"]
            ),
            3
        )

    def test_and_missing_keyword(self):

        self.assertEqual(
            search_and(
                "Python programming",
                ["Python", "Java"]
            ),
            0
        )

    def test_or_search(self):

        self.assertEqual(
            search_or(
                "Python programming",
                ["Python", "Java"]
            ),
            1
        )

    def test_or_no_matches(self):

        self.assertEqual(
            search_or(
                "Software development",
                ["Python", "Java"]
            ),
            0
        )

    def test_and_multiple_documents(self):

        results = search_documents(
            self.documents,
            "Python AND Software",
            "and"
        )

        self.assertEqual(len(results), 2)

    def test_or_multiple_documents(self):

        results = search_documents(
            self.documents,
            "Python OR Software",
            "or"
        )

        self.assertEqual(len(results), 3)

    def test_relevance_ranking(self):

        results = search_documents(
            self.documents,
            "Python OR Software",
            "or"
        )

        ranked = rank_results(results)

        self.assertEqual(
            ranked[0]["filename"],
            "sample2.txt"
        )

    def test_ranking_immutability(self):

        results = [
            {"filename": "a.txt", "occurrences": 1},
            {"filename": "b.txt", "occurrences": 3}
        ]

        ranked = rank_results(results)

        self.assertEqual(
            results[0]["filename"], "a.txt"
        )

        self.assertEqual(
            ranked[0]["filename"], "b.txt"
        )

    def test_text_preview(self):

        preview = generate_preview(
            "Python supports functional programming.",
            ["Python"]
        )

        self.assertIn("Python", preview)

    def test_preview_no_match(self):

        self.assertEqual(
            generate_preview(
                "Python programming", ["Java"]
            ),
            ""
        )

    def test_format_previews(self):

        results = search_documents(
            self.documents, "Python"
        )

        output = format_previews(results)

        self.assertIn("sample1.txt", output)

        self.assertIn("Python", output)


if __name__ == "__main__":
    unittest.main()
