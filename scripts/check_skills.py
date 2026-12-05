#!/usr/bin/env python3
"""Check the shape of every skill: python3 scripts/check_skills.py

Rules, for each folder that holds a SKILL.md:

    front matter   only the keys the Agent Skills spec lists (name, description,
                   license, compatibility, metadata, allowed-tools); name equals
                   the folder; description at most 1,024 characters, no < or >
    length         SKILL.md at most 300 lines
    self-contained no link that leaves the skill folder ("](../") and no call to
                   the repo-root scripts/update-check.sh
    MCP prefixes   allowed-tools names the Zebracat tools under all three prefixes
                   (claude mcp add, the Claude Code plugin, the claude.ai connector)
    words          none of the banned words (in the skill folders and CLAUDE.md)
    try this first a "Try this first" heading

Prints "file:line  why" for each finding and exits 1 if there is any.
Standard library only, no regular expressions.
"""

import argparse
import os
import sys

SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_DESCRIPTION = 1024
MAX_LINES = 300
MCP_PREFIXES = ("mcp__zebracat__*", "mcp__plugin_zebracat_zebracat__*", "mcp__claude_ai_Zebracat__*")
BANNED = ("Runware", "presenter-led", "avatar video", "talking avatar", "AI avatar presenter",
          "Autopilot", "billable minutes")
SKIP_DIRS = {".git", "node_modules", "dist"}


def skill_folders(root):
    return sorted(d for d in os.listdir(root)
                  if d not in SKIP_DIRS and os.path.isfile(os.path.join(root, d, "SKILL.md")))


def front_matter(text):
    """(keys {name: (lineno, inline value)}, description text, end line) of the
    YAML front matter, read line by line: top-level keys start in column 0."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, "", 0
    keys, order, end = {}, [], 0
    for i in range(1, len(lines)):
        line = lines[i]
        if line.strip() == "---":
            end = i
            break
        if line and not line[0].isspace() and not line.startswith("#") and ":" in line:
            key, value = line.split(":", 1)
            keys[key.strip()] = (i + 1, value.strip())
            order.append((i, key.strip()))
    description = ""
    if "description" in keys:
        start = keys["description"][0] - 1
        value = keys["description"][1]
        if value in ("|", ">", "|-", ">-", "|+", ">+"):
            block = []
            for line in lines[start + 1:end]:
                if line and not line[0].isspace():
                    break
                block.append(line)
            indent = min((len(b) - len(b.lstrip()) for b in block if b.strip()), default=0)
            joiner = " " if value.startswith(">") else "\n"
            description = joiner.join(b[indent:] for b in block).rstrip("\n")
            if not value.endswith("-"):
                description += "\n"
        else:
            description = value.strip("\"'")
    return keys, description, end


def check(root):
    findings = []

    def add(rel, lineno, why):
        findings.append(f"{rel}:{lineno}  {why}")

    folders = skill_folders(root)
    for folder in folders:
        rel = os.path.join(folder, "SKILL.md")
        with open(os.path.join(root, rel), encoding="utf-8") as fh:
            text = fh.read()
        keys, description, _ = front_matter(text)
        for key, (lineno, _) in keys.items():
            if key not in SPEC_KEYS:
                add(rel, lineno, f"front matter key '{key}' is not in the Agent Skills spec (move it under metadata)")
        name = keys.get("name", (1, ""))[1].strip("\"'")
        if name != folder:
            add(rel, keys.get("name", (1, ""))[0], f"name '{name}' must equal the folder '{folder}'")
        if not description.strip():
            add(rel, 1, "no description")
        elif len(description) > MAX_DESCRIPTION:
            add(rel, keys["description"][0], f"description is {len(description)} characters (max {MAX_DESCRIPTION})")
        if "<" in description or ">" in description:
            add(rel, keys["description"][0], "description holds < or > (a Claude.ai upload refuses it)")
        count = len(text.rstrip("\n").split("\n"))
        if count > MAX_LINES:
            add(rel, count, f"SKILL.md is {count} lines (max {MAX_LINES})")
        tools = keys.get("allowed-tools", (1, ""))
        for prefix in MCP_PREFIXES:
            if prefix not in tools[1].replace(",", " ").split():
                add(rel, tools[0], f"allowed-tools lacks {prefix}")
        if not any(line.startswith("#") and "try this first" in line.lower() for line in text.split("\n")):
            add(rel, 1, "no 'Try this first' heading")

    files = ["CLAUDE.md"] if os.path.isfile(os.path.join(root, "CLAUDE.md")) else []
    for folder in folders:
        for dirpath, dirnames, filenames in os.walk(os.path.join(root, folder)):
            dirnames.sort()
            for name in sorted(filenames):
                if name.endswith(".md"):
                    files.append(os.path.relpath(os.path.join(dirpath, name), root))
    for rel in files:
        in_skill = rel.split(os.sep)[0] in folders
        with open(os.path.join(root, rel), encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                low = line.lower()
                for word in BANNED:
                    if word.lower() in low:
                        add(rel, lineno, f"banned words '{word}'")
                if in_skill and "](../" in line:
                    add(rel, lineno, "link leaves the skill folder (a single-skill install does not have it)")
                if in_skill and "update-check.sh" in line:
                    add(rel, lineno, "calls the repo-root scripts/update-check.sh (not in a single-skill install)")
    return findings


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(description="Check the shape of every skill.")
    parser.add_argument("--root", default=os.path.dirname(here), help="repo root (default: the parent of scripts/)")
    args = parser.parse_args(argv)
    findings = check(args.root)
    for line in findings:
        print(line)
    if findings:
        print(f"\n{len(findings)} finding(s).", file=sys.stderr)
        return 1
    print(f"check_skills: {len(skill_folders(args.root))} skills pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
