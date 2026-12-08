
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from docx import Document

from document_reader import (
    validate_folder,
    get_supported_files,
    read_txt,
    read_docx,
    read_document,
    load_documents
)


class TestDocumentReader(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

        self.txt_file = self.folder / "sample.txt"
        self.txt_file.write_text(
            "Python supports functional programming.",
            encoding="utf-8"
        )

        self.docx_file = self.folder / "sample.docx"

        document = Document()
        document.add_paragraph("Python programming")
        document.save(self.docx_file)

        self.unsupported_file = self.folder / "sample.csv"
        self.unsupported_file.write_text("Sample data")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_valid_folder(self):
        self.assertTrue(validate_folder(self.folder))

    def test_invalid_folder(self):
        self.assertFalse(
            validate_folder(self.folder / "unknown")
        )

    def test_supported_files(self):
        files = get_supported_files(self.folder)
        self.assertEqual(len(files), 2)

    def test_read_txt(self):
        content = read_txt(self.txt_file)
        self.assertIn("Python", content)

    def test_read_docx(self):
        content = read_docx(self.docx_file)
        self.assertEqual(content, "Python programming")

    def test_read_document(self):
        content = read_document(self.txt_file)
        self.assertIn("functional programming", content)

    def test_unsupported_file(self):
        with self.assertRaises(ValueError):
            read_document(self.unsupported_file)

    def test_load_documents(self):
        files = get_supported_files(self.folder)
        documents = load_documents(files)

        self.assertEqual(len(documents), 2)

    def test_unreadable_document(self):
        broken_file = self.folder / "broken.docx"
        broken_file.write_text("Invalid Word document")

        files = get_supported_files(self.folder)
        documents = load_documents(files)

        self.assertEqual(len(documents), 2)


if __name__ == "__main__":
    unittest.main()
