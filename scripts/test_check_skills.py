#!/usr/bin/env python3
"""Offline tests for check_skills.py: python3 scripts/test_check_skills.py"""

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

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

Signed out? Run `zebracat login`, or set `ZEBRACAT_API_KEY`.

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
                     "15 billable minutes"):
            self.write("zebracat-demo/references/notes.md", f"Use {word}.\n")
            self.assertFinding("banned words")

    def test_banned_words_in_claude_md(self):
        self.write("CLAUDE.md", "Design a reusable AI avatar presenter.\n")
        self.assertFinding("CLAUDE.md:1  banned words")

    def test_try_this_first_heading(self):
        self.write("zebracat-demo/SKILL.md", GOOD.replace("## Try this first", "## Start"))
        self.assertFinding("no 'Try this first' heading")


    # Repo-level checks (SK5): versions, the Cursor list, the README, the README table.

    def write_json(self, rel, data):
        os.makedirs(os.path.dirname(os.path.join(self.root, rel)) or self.root, exist_ok=True)
        self.write(rel, json.dumps(data))

    def test_a_skill_that_names_only_the_api_key(self):
        self.write("zebracat-demo/SKILL.md", GOOD.replace("Run `zebracat login`, or set", "Set"))
        self.assertFinding("does not send people to `zebracat login`")

    def test_auth_status_exit_code_is_not_a_sign_in(self):
        self.write("CLAUDE.md", "Use the CLI when `zebracat auth status` exits 0.\n")
        self.assertFinding("exits 0 signed out too")

    def test_version_file_must_match_skill_metadata(self):
        self.write("VERSION", "1.4.0\n")
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.write("VERSION", "1.5.0\n")
        self.assertFinding("metadata.version is '1.4.0', VERSION is '1.5.0'")

    def test_manifest_version_must_match(self):
        self.write("VERSION", "1.4.0\n")
        self.write_json(".claude-plugin/marketplace.json", {"plugins": [{"version": "1.3.2"}]})
        self.assertFinding(".claude-plugin/marketplace.json:1  version is '1.3.2'")

    def test_cursor_list_must_equal_the_folders(self):
        self.write_json(".cursor-plugin/plugin.json", {"skills": ["./zebracat-demo/"]})
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        os.makedirs(os.path.join(self.root, "zebracat-new"))
        self.write("zebracat-new/SKILL.md", GOOD.replace("name: zebracat-demo", "name: zebracat-new"))
        self.assertFinding("skills list ['zebracat-demo'] is not the skill folders")

    def test_readme_must_name_every_skill(self):
        self.write("README.md", "# Skills\n\nzebracat-demo makes demos.\n")
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.write("README.md", "# Skills\n")
        self.assertFinding("README.md:1  does not name the skill zebracat-demo")

    def test_readme_table_must_be_the_generated_one(self):
        os.makedirs(os.path.join(self.root, "scripts"))
        for name in ("readme_table.py", "check_names.py"):
            shutil.copy(os.path.join(HERE, name), os.path.join(self.root, "scripts", name))
        caps = {"categories": ["Inspiration"], "capabilities": [
            {"category": "Inspiration", "section": "Viral videos", "method": "GET", "path": "/inspiration",
             "mcp": "search_inspiration", "cli": "inspiration search"}]}
        self.write_json("scripts/capabilities.json", caps)
        import readme_table
        table = readme_table.render(caps)
        self.write("README.md", "zebracat-demo\n\n" + table + "\n")
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.write("README.md", "zebracat-demo\n\n" + table.replace("search_inspiration", "find_videos") + "\n")
        self.assertFinding("the capabilities table is not the generated one")

    def test_package_sh_makes_one_zip_per_skill(self):
        os.makedirs(os.path.join(self.root, "scripts"))
        shutil.copy(os.path.join(HERE, "package.sh"), os.path.join(self.root, "scripts", "package.sh"))
        out = os.path.join(self.root, "out")
        subprocess.run(["bash", os.path.join(self.root, "scripts", "package.sh"), out],
                       check=True, capture_output=True)
        self.assertEqual(sorted(os.listdir(out)), ["zebracat-demo.zip"])
        with zipfile.ZipFile(os.path.join(out, "zebracat-demo.zip")) as zf:
            names = zf.namelist()
        self.assertIn("zebracat-demo/SKILL.md", names)
        self.assertIn("zebracat-demo/references/notes.md", names)
        self.assertTrue(all(n.startswith("zebracat-demo/") for n in names), names)


if __name__ == "__main__":
    unittest.main()
