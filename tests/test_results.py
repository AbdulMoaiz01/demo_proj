
import unittest

from io import StringIO
from contextlib import redirect_stdout

from result_handler import (
    calculate_total_matches,
    generate_summary,
    format_results,
    display_results
)


class TestResultHandler(unittest.TestCase):

    def setUp(self):

        self.results = [
            {
                "filename": "sample1.txt",
                "occurrences": 2
            },
            {
                "filename": "sample2.txt",
                "occurrences": 1
            },
            {
                "filename": "sample3.docx",
                "occurrences": 2
            }
        ]

    def test_total_occurrences(self):
        self.assertEqual(
            calculate_total_matches(self.results),
            5
        )

    def test_empty_results_total(self):
        self.assertEqual(
            calculate_total_matches([]),
            0
        )

    def test_generate_summary(self):

        summary = generate_summary(self.results, 3)

        self.assertEqual(
            summary["documents_searched"], 3
        )

        self.assertEqual(
            summary["matching_documents"], 3
        )

        self.assertEqual(
            summary["total_occurrences"], 5
        )

    def test_empty_summary(self):

        summary = generate_summary([], 3)

        self.assertEqual(
            summary["matching_documents"], 0
        )

        self.assertEqual(
            summary["total_occurrences"], 0
        )

    def test_format_results(self):

        output = format_results(self.results)

        self.assertIn("sample1.txt", output)
        self.assertIn("sample2.txt", output)
        self.assertIn("sample3.docx", output)
        self.assertIn("Occurrences", output)

    def test_format_empty_results(self):

        self.assertEqual(
            format_results([]),
            "No matching documents found."
        )

    def test_long_filename(self):

        results = [
            {
                "filename":
                    "very_long_software_engineering_document.txt",
                "occurrences": 4
            }
        ]

        output = format_results(results)

        self.assertIn(
            results[0]["filename"],
            output
        )

    def test_display_results(self):

        output = StringIO()

        with redirect_stdout(output):
            display_results(self.results, 3)

        text = output.getvalue()

        self.assertIn("SEARCH RESULTS", text)
        self.assertIn("Total occurrences: 5", text)
        self.assertIn("Matching documents: 3", text)


if __name__ == "__main__":
    unittest.main()
