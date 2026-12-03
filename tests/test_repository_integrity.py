import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RepositoryDocumentationTests(unittest.TestCase):
    def test_project_documentation_exists(self):
        self.assertTrue((ROOT / "biodiesel-analysis/README.md").is_file())
        self.assertTrue((ROOT / "building-energy-analysis/README.md").is_file())

    def test_requirements_are_present(self):
        requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        for package in ("numpy", "matplotlib", "scipy", "pandas", "seaborn"):
            self.assertIn(package, requirements)

if __name__ == "__main__":
    unittest.main()
