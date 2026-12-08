#!/usr/bin/env python3
"""Offline tests for readme_table.py: python3 scripts/test_readme_table.py"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import readme_table  # noqa: E402

CAPS = {
    "categories": ["Videos", "Library", "Legacy"],
    "capabilities": [
        {"category": "Videos", "section": "Make a video", "method": "POST", "path": "/videos",
         "mcp": "create_video", "cli": "video create"},
        {"category": "Videos", "section": "Older ways (deprecated)", "method": "GET", "path": "/projects",
         "mcp": "list_projects", "cli": None},
        {"category": "Library", "section": "Uploads", "method": None, "path": None,
         "mcp": "list_media", "cli": None},
        {"category": "Library", "section": "Uploads", "method": "GET", "path": "/uploads",
         "mcp": "list_uploads", "cli": "upload list"},
        {"category": "Library", "section": "API keys", "method": "GET", "path": "/api_keys",
         "mcp": None, "cli": None},
        {"category": "Legacy", "section": "First generation", "method": "POST", "path": "/video/idea",
         "mcp": "create_video_from_idea", "cli": None},
    ],
    "deprecated": {"rest": ["GET /projects"], "mcp": ["list_media"]},
}


class ReadmeTableTest(unittest.TestCase):
    def test_rows(self):
        table = readme_table.render(CAPS)
        lines = table.split("\n")
        self.assertEqual(lines[0], readme_table.BEGIN)
        self.assertEqual(lines[-1], readme_table.END)
        videos, library = lines[3], lines[4]
        self.assertEqual(len(lines), 6, table)
        self.assertIn("| **Videos** | Make a video | `create_video` | `video create` | `POST /videos` |", videos)
        self.assertIn("| **Library** | Uploads; API keys | `list_uploads` | `upload list` | `GET /uploads`, `GET /api_keys` |",
                      library)

    def test_deprecated_and_legacy_rows_are_left_out(self):
        table = readme_table.render(CAPS)
        for old in ("list_projects", "/projects", "deprecated", "list_media", "Legacy", "/video/idea", "None"):
            self.assertNotIn(old, table)

    def test_a_category_without_a_skill_line_fails(self):
        caps = dict(CAPS, categories=["Videos", "Brand new"])
        with self.assertRaises(SystemExit):
            readme_table.render(caps)

    def test_splice_replaces_only_the_marked_block(self):
        readme = f"# Top\n\n{readme_table.BEGIN}\nold table\n{readme_table.END}\n\n## After\n"
        out = readme_table.splice(readme, "NEW")
        self.assertEqual(out, "# Top\n\nNEW\n\n## After\n")

    def test_splice_needs_the_markers(self):
        with self.assertRaises(SystemExit):
            readme_table.splice("# no markers\n", "NEW")


if __name__ == "__main__":
    unittest.main()
