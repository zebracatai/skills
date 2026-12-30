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

And for the repo, when the files are there:

    versions       VERSION, every SKILL.md metadata.version and the plugin manifests agree
    cursor list    .cursor-plugin/plugin.json "skills" lists exactly the skill folders
    README         names every skill folder
    README table   the capabilities table is what scripts/readme_table.py makes

Prints "file:line  why" for each finding and exits 1 if there is any.
Standard library only, no regular expressions.
"""

import argparse
import json
import os
import sys

SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_DESCRIPTION = 1024
MAX_LINES = 300
MCP_PREFIXES = ("mcp__zebracat__*", "mcp__plugin_zebracat_zebracat__*", "mcp__claude_ai_Zebracat__*")
BANNED = ("Runware", "presenter-led", "avatar video", "talking avatar", "AI avatar presenter",
          "billable minutes")
SKIP_DIRS = {".git", "node_modules", "dist"}
# (file, path to the version) for each manifest that carries the release version.
MANIFESTS = (
    (".claude-plugin/plugin.json", ("version",)),
    (".claude-plugin/marketplace.json", ("plugins", 0, "version")),
    (".codex-plugin/plugin.json", ("version",)),
    (".cursor-plugin/plugin.json", ("version",)),
    ("gemini-extension.json", ("version",)),
)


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


def metadata_version(text, end):
    """The metadata.version of a SKILL.md front matter, or None."""
    inside = False
    for line in text.split("\n")[1:end]:
        if line and not line[0].isspace():
            inside = line.split(":", 1)[0].strip() == "metadata"
            continue
        if inside and line.strip().startswith("version:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return None


def check_repo(root, folders, add):
    """The repo-level checks; each runs only when its file is there."""
    version_file = os.path.join(root, "VERSION")
    if os.path.isfile(version_file):
        with open(version_file, encoding="utf-8") as fh:
            version = fh.read().strip()
        for folder in folders:
            rel = os.path.join(folder, "SKILL.md")
            with open(os.path.join(root, rel), encoding="utf-8") as fh:
                text = fh.read()
            _, _, end = front_matter(text)
            found = metadata_version(text, end)
            if found != version:
                add(rel, 1, f"metadata.version is {found!r}, VERSION is {version!r}")
        for rel, keys in MANIFESTS:
            if not os.path.isfile(os.path.join(root, rel)):
                continue
            with open(os.path.join(root, rel), encoding="utf-8") as fh:
                value = json.load(fh)
            for key in keys:
                value = value[key]
            if value != version:
                add(rel, 1, f"version is {value!r}, VERSION is {version!r}")

    cursor = os.path.join(root, ".cursor-plugin", "plugin.json")
    if os.path.isfile(cursor):
        with open(cursor, encoding="utf-8") as fh:
            listed = [p.strip("./") for p in json.load(fh).get("skills", [])]
        if sorted(listed) != folders:
            add(".cursor-plugin/plugin.json", 1,
                f"skills list {sorted(listed)} is not the skill folders {folders}")

    readme = os.path.join(root, "README.md")
    if os.path.isfile(readme):
        with open(readme, encoding="utf-8") as fh:
            text = fh.read()
        for folder in folders:
            if folder not in text:
                add("README.md", 1, f"does not name the skill {folder}")
        table = os.path.join(root, "scripts", "readme_table.py")
        snapshot = os.path.join(root, "scripts", "capabilities.json")
        if os.path.isfile(table) and os.path.isfile(snapshot):
            sys.path.insert(0, os.path.dirname(table))
            try:
                import readme_table
                with open(snapshot, encoding="utf-8") as fh:
                    caps = json.load(fh)
                if readme_table.splice(text, readme_table.render(caps)) != text:
                    add("README.md", 1, "the capabilities table is not the generated one (run python3 scripts/readme_table.py)")
            finally:
                sys.path.pop(0)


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
        if "`zebracat login`" not in text:
            add(rel, 1, "does not send people to `zebracat login` (an API key is not the only way in)")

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
                if "auth status` exits 0" in line:
                    add(rel, lineno, "`zebracat auth status` exits 0 signed out too: read \"authenticated\" in its answer")
                if in_skill and "](../" in line:
                    add(rel, lineno, "link leaves the skill folder (a single-skill install does not have it)")
                if in_skill and "update-check.sh" in line:
                    add(rel, lineno, "calls the repo-root scripts/update-check.sh (not in a single-skill install)")
    check_repo(root, folders, add)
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
