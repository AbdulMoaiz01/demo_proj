
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from docx import Document

from document_reader import (
    validate_folder,
    get_supported_files,
    load_documents
)

from search_engine import search_documents

from result_handler import (
    generate_summary,
    format_results
)


class TestIntegration(unittest.TestCase):

    def setUp(self):

        self.temp_dir = TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

        self.addCleanup(self.temp_dir.cleanup)

        txt_file = self.folder / "sample1.txt"

        txt_file.write_text(
            "Python supports functional programming. "
            "Python is useful.",
            encoding="utf-8"
        )

        document = Document()

        document.add_paragraph(
            "PYTHON supports functional programming."
        )

        document.save(
            self.folder / "sample2.docx"
        )

    def load_test_documents(self):

        files = get_supported_files(self.folder)

        return load_documents(files)

    def test_folder_to_document_loading(self):

        self.assertTrue(
            validate_folder(self.folder)
        )

        documents = self.load_test_documents()

        self.assertEqual(len(documents), 2)

    def test_reader_to_keyword_search(self):

        documents = self.load_test_documents()

        results = search_documents(
            documents, "Python", "keyword"
        )

        self.assertEqual(len(results), 2)

        self.assertEqual(
            results[0]["occurrences"], 2
        )

        self.assertEqual(
            results[1]["occurrences"], 1
        )

    def test_reader_to_phrase_search(self):

        documents = self.load_test_documents()

        results = search_documents(
            documents,
            "functional programming",
            "phrase"
        )

        self.assertEqual(len(results), 2)

    def test_search_to_result_summary(self):

        documents = self.load_test_documents()

        results = search_documents(
            documents, "Python"
        )

        summary = generate_summary(
            results, len(documents)
        )

        self.assertEqual(
            summary["documents_searched"], 2
        )

        self.assertEqual(
            summary["matching_documents"], 2
        )

        self.assertEqual(
            summary["total_occurrences"], 3
        )

    def test_complete_search_workflow(self):

        documents = self.load_test_documents()

        results = search_documents(
            documents, "Python"
        )

        output = format_results(results)

        self.assertIn("sample1.txt", output)

        self.assertIn("sample2.docx", output)

        self.assertIn("Occurrences", output)

    def test_no_matching_documents(self):

        documents = self.load_test_documents()

        results = search_documents(
            documents, "Java"
        )

        summary = generate_summary(
            results, len(documents)
        )

        self.assertEqual(results, [])

        self.assertEqual(
            summary["total_occurrences"], 0
        )

    def test_corrupted_document_handling(self):

        broken_file = self.folder / "broken.docx"

        broken_file.write_text(
            "This is not a valid Word document."
        )

        documents = self.load_test_documents()

        self.assertEqual(len(documents), 2)

        results = search_documents(
            documents, "Python"
        )

        self.assertEqual(len(results), 2)


if __name__ == "__main__":
    unittest.main()
