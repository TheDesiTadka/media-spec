import subprocess
import sys
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent.parent


class TestUmsValidation(unittest.TestCase):
    def test_validate_schemas_and_catalogs(self):
        res = subprocess.run(
            [sys.executable, str(REPO_ROOT / "tools" / "validate_schemas.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + "\n" + res.stderr)

    def test_validate_examples(self):
        res = subprocess.run(
            [sys.executable, str(REPO_ROOT / "tools" / "validate_examples.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + "\n" + res.stderr)


if __name__ == "__main__":
    unittest.main()
