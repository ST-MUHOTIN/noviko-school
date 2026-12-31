import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "research/planner.py": "planner.py",
    "research/evidence.py": "evidence.py",
    "research/competitors.py": "competitors.py",
    "metrics/normalizer.py": "normalizer.py",
}


class SourceSyncTests(unittest.TestCase):
    def test_packaged_modules_match_repository_sources(self):
        for original, packaged in SOURCES.items():
            with self.subTest(original=original):
                self.assertEqual(
                    (ROOT / original).read_text(encoding="utf-8"),
                    (ROOT / "src/noviko_research" / packaged).read_text(encoding="utf-8"),
                )
