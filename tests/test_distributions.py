import json
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DistributionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        command = [sys.executable, str(ROOT / "scripts/build_distributions.py"), "--project-root", str(ROOT), "--version", "ci-test"]
        subprocess.run(command, check=True, cwd=ROOT)
        cls.archives = sorted((ROOT / "dist").glob("*-ci-test.zip"))

    def test_seven_archives_and_manifest(self):
        self.assertEqual(len(self.archives), 7)
        self.assertTrue((ROOT / "dist" / "DELIVERY-MANIFEST.json").is_file())

    def test_zip_integrity(self):
        for archive in self.archives:
            with self.subTest(archive=archive.name), zipfile.ZipFile(archive) as zf:
                self.assertIsNone(zf.testzip())
                self.assertTrue(zf.namelist())

    def test_runtime_formats_are_distinct(self):
        runtime = [p for p in self.archives if p.name != "manualletaren-project-ci-test.zip"]
        self.assertEqual(len(runtime), 6)
        self.assertIn("manualletaren-claude-plugin-ci-test.zip", {p.name for p in runtime})
        with_archives = []
        for archive in runtime:
            with zipfile.ZipFile(archive) as zf:
                with_archives.append(frozenset(zf.namelist()))
        self.assertGreater(len(set(with_archives)), 1)


if __name__ == "__main__":
    unittest.main()
