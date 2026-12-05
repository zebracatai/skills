#!/usr/bin/env python3
"""Offline tests for check_skills.py: python3 scripts/test_check_skills.py"""

import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import check_skills  # noqa: E402

GOOD = """---
name: zebracat-demo
description: |
  Make a demo video. Use when the user says "make a demo".
  Not for: translating (use zebracat-translate).
allowed-tools: Bash, Read, mcp__zebracat__*, mcp__plugin_zebracat_zebracat__*, mcp__claude_ai_Zebracat__*
metadata:
  version: "1.4.0"
---

# Demo

## Try this first

> Make a 20-second demo video about our app.

Transport rules: https://github.com/zebracatai/skills/blob/main/CLAUDE.md
"""


class CheckSkillsTest(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)
        os.makedirs(os.path.join(self.root, "zebracat-demo", "references"))
        self.write("zebracat-demo/SKILL.md", GOOD)
        self.write("zebracat-demo/references/notes.md", "# Notes\n")
        self.write("CLAUDE.md", "# Repo\n")

    def write(self, rel, text):
        with open(os.path.join(self.root, rel), "w", encoding="utf-8") as fh:
            fh.write(text)

    def run_check(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = check_skills.main(["--root", self.root])
        return code, out.getvalue()

    def assertFinding(self, needle):
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn(needle, out)

    def test_good_skill_passes(self):
        code, out = self.run_check()
        self.assertEqual(code, 0, out)

    def test_description_over_1024_characters(self):
        long = "  " + "word " * 210 + "\n"
        self.write("zebracat-demo/SKILL.md", GOOD.replace('  Not for: translating (use zebracat-translate).\n', long))
        self.assertFinding("description is")

    def test_angle_brackets_in_description(self):
        self.write("zebracat-demo/SKILL.md", GOOD.replace('says "make a demo"', 'says "make a demo of <product>"'))
        self.assertFinding("description holds < or >")

    def test_key_outside_the_spec(self):
        self.write("zebracat-demo/SKILL.md", GOOD.replace("name: zebracat-demo\n", "version: 1.3.1\nname: zebracat-demo\n"))
        self.assertFinding("front matter key 'version'")

    def test_name_must_equal_folder(self):
        self.write("zebracat-demo/SKILL.md", GOOD.replace("name: zebracat-demo", "name: zebracat-other"))
        self.assertFinding("must equal the folder")

    def test_skill_over_300_lines(self):
        self.write("zebracat-demo/SKILL.md", GOOD + "line\n" * 300)
        self.assertFinding("lines (max 300)")

    def test_link_leaving_the_skill_folder(self):
        self.write("zebracat-demo/references/notes.md", "Full ladder in [CLAUDE.md](../CLAUDE.md).\n")
        self.assertFinding("zebracat-demo/references/notes.md:1  link leaves the skill folder")

    def test_root_update_check_call(self):
        self.write("zebracat-demo/SKILL.md", GOOD + '"${SKILL_DIR}/scripts/update-check.sh"\n')
        self.assertFinding("update-check.sh")

    def test_missing_mcp_prefix(self):
        self.write("zebracat-demo/SKILL.md", GOOD.replace(", mcp__claude_ai_Zebracat__*", ""))
        self.assertFinding("allowed-tools lacks mcp__claude_ai_Zebracat__*")

    def test_banned_words_in_a_skill(self):
        for word in ("a Zebracat (Runware) voice", "presenter-led videos", "making avatar videos",
                     "Autopilot", "15 billable minutes"):
            self.write("zebracat-demo/references/notes.md", f"Use {word}.\n")
            self.assertFinding("banned words")

    def test_banned_words_in_claude_md(self):
        self.write("CLAUDE.md", "Design a reusable AI avatar presenter.\n")
        self.assertFinding("CLAUDE.md:1  banned words")

    def test_try_this_first_heading(self):
        self.write("zebracat-demo/SKILL.md", GOOD.replace("## Try this first", "## Start"))
        self.assertFinding("no 'Try this first' heading")


if __name__ == "__main__":
    unittest.main()
