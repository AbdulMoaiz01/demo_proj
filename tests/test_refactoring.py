
import unittest

from search_engine import (
    create_search_result,
    validate_search_input,
    get_search_functions,
    search_documents
)

from text_processor import WORD_VARIATIONS

class TestRefactoring(unittest.TestCase):

    def test_create_search_result(self):

        document = {
            "filename": "sample.txt",
            "content": "Python Python"
        }

        result = create_search_result(
            document,
            lambda text: 2,
            lambda text: text
        )

        self.assertEqual(
            result["occurrences"], 2
        )

        self.assertEqual(
            result["filename"], "sample.txt"
        )

    def test_no_preview_for_unmatched_document(self):

        document = {
            "filename": "sample.txt",
            "content": "Java"
        }

        def unexpected_preview(text):

            self.fail(
                "Preview should not be generated"
            )

        result = create_search_result(
            document,
            lambda text: 0,
            unexpected_preview
        )

        self.assertIsNone(result)

    def test_search_input_validation(self):

        self.assertEqual(
            validate_search_input(
                "  Python  ", "keyword"
            ),
            "Python"
        )

    def test_search_function_selection(self):

        search_function, preview_function = (
            get_search_functions(
                "Python", "keyword"
            )
        )

        self.assertEqual(
            search_function("Python Python"),
            2
        )

        self.assertIn(
            "Python",
            preview_function("Learning Python")
        )

    def test_read_only_word_variations(self):

        with self.assertRaises(TypeError):

            WORD_VARIATIONS["new"] = "value"

    def test_documents_remain_unchanged(self):

        documents = [
            {
                "filename": "sample.txt",
                "content": "Python Python"
            }
        ]

        original = [
            document.copy()
            for document in documents
        ]

        search_documents(
            documents, "Python"
        )

        self.assertEqual(
            documents, original
        )

if __name__ == "__main__":

    unittest.main()