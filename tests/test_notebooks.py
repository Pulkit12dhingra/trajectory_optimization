"""Dependency-free structural regression checks for tracked Jupyter notebooks."""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class NotebookIntegrityTests(unittest.TestCase):
    def test_repository_contains_notebooks(self):
        notebooks = sorted(
            path for path in ROOT.rglob("*.ipynb")
            if ".git" not in path.parts and ".venv" not in path.parts
        )
        self.assertTrue(notebooks, "No Jupyter notebooks were discovered")

    def test_notebooks_are_valid_nbformat_documents(self):
        notebooks = sorted(
            path for path in ROOT.rglob("*.ipynb")
            if ".git" not in path.parts and ".venv" not in path.parts
        )
        self.assertTrue(notebooks, "No Jupyter notebooks were discovered")

        for path in notebooks:
            with self.subTest(notebook=path.relative_to(ROOT)):
                document = json.loads(path.read_text(encoding="utf-8"))
                self.assertIsInstance(document, dict)
                self.assertEqual(document.get("nbformat"), 4)
                self.assertIsInstance(document.get("nbformat_minor"), int)
                self.assertIsInstance(document.get("metadata"), dict)
                cells = document.get("cells")
                self.assertIsInstance(cells, list)
                for index, cell in enumerate(cells):
                    with self.subTest(cell=index):
                        self.assertIsInstance(cell, dict)
                        self.assertIn(cell.get("cell_type"), {"code", "markdown", "raw"})
                        self.assertTrue(
                            isinstance(cell.get("source"), (str, list)),
                            "Cell source must be text or a list of text lines",
                        )


if __name__ == "__main__":
    unittest.main()
