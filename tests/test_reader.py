import unittest
import docx


class TestEnvironment(unittest.TestCase):

    def test_docx_library(self):
        self.assertIsNotNone(docx)


if __name__ == "__main__":
    unittest.main()