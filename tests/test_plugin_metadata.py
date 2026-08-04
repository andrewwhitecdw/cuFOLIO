import json
import unittest
from pathlib import Path


class PluginMetadataTests(unittest.TestCase):
    def test_cursor_keywords_unique(self):
        path = Path(__file__).resolve().parent.parent / ".cursor-plugin" / "plugin.json"
        data = json.loads(path.read_text())
        keywords = data["keywords"]
        self.assertEqual(len(keywords), len(set(keywords)),
                         f"duplicate keywords found: {keywords}")


if __name__ == "__main__":
