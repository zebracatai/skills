#!/usr/bin/env python3
"""Offline tests for check_names.py: python3 scripts/test_check_names.py"""

import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import check_names  # noqa: E402

DATA = os.path.join(HERE, "testdata")

GOOD_SKILL = """---
name: zebracat-demo
---
# Demo

Make it with `create_video(brief)`, then poll `get_video(task_id)`.
REST: `POST /videos`, then `GET /videos/{task_id}` and `GET /videos/<task_id>/plan`.
CLI: `zebracat video create`, `zebracat auth status`, `zebracat post`, `zebracat swap --dry-run`.

```bash
curl -sS https://api.zebracat.ai/api/v1/public/account -H "X-API-KEY: $ZEBRACAT_API_KEY"
zebracat auth whoami
```
"""


class CheckNamesTest(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)
        os.makedirs(os.path.join(self.root, "zebracat-demo"))
        self.write("zebracat-demo/SKILL.md", GOOD_SKILL)
        self.allow = os.path.join(self.root, "allow.txt")
        self.not_covered = os.path.join(self.root, "not-covered.txt")
        self.write("allow.txt", "")
        self.write("not-covered.txt", "")
        self.catalog = os.path.join(DATA, "catalog.json")

    def write(self, rel, text):
        with open(os.path.join(self.root, rel), "w", encoding="utf-8") as fh:
            fh.write(text)

    def run_check(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = check_names.main([
                "--root", self.root,
                "--openapi", os.path.join(DATA, "openapi.json"),
                "--tools", os.path.join(DATA, "tools.json"),
                "--cli", os.path.join(DATA, "cli.json"),
                "--catalog", self.catalog,
                "--allow", self.allow,
                "--not-covered", self.not_covered,
            ])
        return code, out.getvalue()

    def assertFinding(self, needle, where):
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn(where, out)
        self.assertIn(needle, out)

    def test_clean_repo_passes(self):
        code, out = self.run_check()
        self.assertEqual(code, 0, out)

    def test_dead_rest_path_in_a_url(self):
        self.write("INSTALL.md", "```bash\ncurl https://api.zebracat.ai/api/v1/public/account/balance \\\n```\n")
        self.assertFinding("/api/v1/public/account/balance", "INSTALL.md:2")

    def test_dead_rest_operation_in_a_code_span(self):
        self.write("README.md", "Read the balance with `GET /account/balance`.\n")
        self.assertFinding("GET /account/balance", "README.md:1")

    def test_rest_method_must_match(self):
        self.write("README.md", "`DELETE /videos/{task_id}`\n")
        self.assertFinding("DELETE /videos/{task_id}", "README.md:1")

    def test_deprecated_rest_operation_fails_unless_allowed(self):
        self.write("README.md", "Old: `POST /video/idea`\n")
        self.assertFinding("deprecated operation", "README.md:1")
        self.write("allow.txt", "README.md /video/idea\n")
        self.assertEqual(self.run_check()[0], 0)

    def test_dead_cli_command(self):
        self.write("INSTALL.md", "```bash\nzebracat whoami\n```\n")
        self.assertFinding("zebracat whoami", "INSTALL.md:2")

    def test_dead_cli_subcommand(self):
        self.write("README.md", "Run `zebracat video publish`.\n")
        self.assertFinding("zebracat video publish", "README.md:1")

    def test_two_code_spans_on_a_line_are_read_apart(self):
        self.write("README.md", "If `zebracat` is installed (`zebracat auth status`), use `zebracat` `curl` too.\n")
        self.assertEqual(self.run_check()[0], 0)

    def test_unknown_tool_call(self):
        self.write("zebracat-demo/extra.md", "Call `make_movie(brief)`.\n")
        self.assertFinding("make_movie(", "zebracat-demo/extra.md:1")

    def test_deprecated_tool_outside_the_allow_list(self):
        self.write("zebracat-demo/extra.md", "Then `list_projects(limit=5)`.\n")
        self.assertFinding("deprecated MCP tool", "zebracat-demo/extra.md:1")

    def test_deprecated_tool_in_an_allowed_file_passes(self):
        self.write("README.md", "Old names: `list_projects` (now `list_videos`).\n")
        self.write("allow.txt", "README.md list_projects\n")
        self.assertEqual(self.run_check()[0], 0)

    def test_tool_missing_from_every_file(self):
        self.write("zebracat-demo/SKILL.md", GOOD_SKILL.replace("then poll `get_video(task_id)`", "then wait"))
        self.assertFinding("get_video  live MCP tool no skill names", "(coverage)")

    def test_not_covered_list_lets_a_tool_go_unnamed(self):
        self.write("zebracat-demo/SKILL.md", GOOD_SKILL.replace("then poll `get_video(task_id)`", "then wait"))
        self.write("not-covered.txt", "get_video a later skill covers it\n")
        self.assertEqual(self.run_check()[0], 0)

    def test_stale_not_covered_line_fails(self):
        self.write("not-covered.txt", "get_video a later skill covers it\n")
        self.assertFinding("a skill names it now", "not-covered.txt:1")

    def test_catalog_slug_with_no_folder(self):
        self.write("catalog.json", '{"skills": [{"name": "zebracat-demo"}, {"name": "zebracat-script"}]}')
        self.catalog = os.path.join(self.root, "catalog.json")
        self.assertFinding("zebracat-script  in skills.json but no folder", "(catalog)")

    def test_skill_folder_missing_from_catalog(self):
        os.makedirs(os.path.join(self.root, "zebracat-swap"))
        self.write("zebracat-swap/SKILL.md", "# Swap\n")
        self.assertFinding("zebracat-swap  skill folder missing from skills.json", "(catalog)")

    def test_changelog_is_not_read(self):
        self.write("CHANGELOG.md", "Removed `zebracat whoami` and `GET /account/balance`.\n")
        self.assertEqual(self.run_check()[0], 0)


if __name__ == "__main__":
    unittest.main()
