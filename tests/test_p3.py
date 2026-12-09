
import unittest

from document_reader import filter_documents

from text_processor import (
    advanced_normalize,
    tokenize,
    stem_word,
    process_advanced_text
)

from search_engine import (
    search_advanced,
    generate_advanced_preview,
    search_documents
)

from history_manager import (
    create_history_entry,
    add_history,
    clear_history,
    format_history
)


class TestP3Features(unittest.TestCase):

    def setUp(self):

        self.documents = [
            {
                "filename": "sample1.txt",
                "content": "Python programming"
            },
            {
                "filename": "sample2.txt",
                "content": "Software development"
            },
            {
                "filename": "sample3.docx",
                "content": "Python programs"
            }
        ]

    def test_filter_all(self):

        self.assertEqual(
            len(filter_documents(self.documents, "all")),
            3
        )

    def test_filter_txt(self):

        self.assertEqual(
            len(filter_documents(self.documents, "txt")),
            2
        )

    def test_filter_docx(self):

        self.assertEqual(
            len(filter_documents(self.documents, "docx")),
            1
        )

    def test_filter_invalid_type(self):

        with self.assertRaises(ValueError):

            filter_documents(self.documents, "pdf")

    def test_filter_case_insensitive(self):

        self.assertEqual(
            len(filter_documents(self.documents, "TXT")),
            2
        )

    def test_filter_immutability(self):

        filter_documents(self.documents, "txt")

        self.assertEqual(len(self.documents), 3)

    def test_advanced_normalization(self):

        self.assertEqual(
            advanced_normalize("CAFÉ"),
            "cafe"
        )

    def test_tokenization(self):

        self.assertEqual(
            tokenize("Python, Software!"),
            ["python", "software"]
        )

    def test_stemming(self):

        self.assertEqual(
            stem_word("programming"),
            "program"
        )

    def test_plural_stemming(self):

        self.assertEqual(
            stem_word("programs"),
            "program"
        )

    def test_advanced_processing(self):

        self.assertEqual(
            process_advanced_text(
                "Programs Programming"
            ),
            ["program", "program"]
        )

    def test_advanced_search(self):

        self.assertEqual(
            search_advanced(
                "Programs Programming Programmed",
                "program"
            ),
            3
        )

    def test_advanced_no_match(self):

        self.assertEqual(
            search_advanced(
                "Software development",
                "Python"
            ),
            0
        )

    def test_invalid_advanced_query(self):

        with self.assertRaises(ValueError):

            search_advanced(
                "Python Software",
                "Python Software"
            )

    def test_advanced_preview(self):

        preview = generate_advanced_preview(
            "Students are programming.",
            "program"
        )

        self.assertIn("programming", preview)

    def test_advanced_document_search(self):

        results = search_documents(
            self.documents,
            "program",
            "advanced"
        )

        self.assertEqual(len(results), 2)

    def test_create_history_entry(self):

        results = [
            {
                "filename": "sample1.txt",
                "occurrences": 2
            }
        ]

        entry = create_history_entry(
            "Python",
            "keyword",
            "all",
            "documents",
            3,
            results
        )

        self.assertEqual(
            entry["total_occurrences"], 2
        )

        self.assertEqual(
            entry["matching_documents"], 1
        )

    def test_add_history(self):

        history = []

        entry = {"query": "Python"}

        updated_history = add_history(
            history, entry
        )

        self.assertEqual(
            len(updated_history), 1
        )

        self.assertEqual(len(history), 0)

    def test_clear_history(self):

        history = [{"query": "Python"}]

        self.assertEqual(
            clear_history(history),
            []
        )

        self.assertEqual(len(history), 1)

    def test_empty_history(self):

        self.assertEqual(
            format_history([]),
            "No search history available."
        )


if __name__ == "__main__":

    unittest.main()
