#!/usr/bin/env python3
"""Check that the skills only name what the live Zebracat API, MCP server and CLI have.

Run before every pull request:

    python3 scripts/check_names.py

Each input is a URL or a local file (the tests use small fixture files):

    --openapi  the public OpenAPI schema
    --tools    the MCP tool list (GET /api/v1/public/mcp/tools)
    --cli      the CLI's command list (zebracat-cli golden commands_list.json)
    --catalog  the skills catalog served by mcp.zebracat.ai/skills.json

What it checks, in every *.md file of the repo except CHANGELOG.md:

    REST     a code span or code block holding `METHOD /path` names a live
             operation; any token starting with https://api.zebracat.ai/api/
             is a live path. Deprecated operations fail unless allowed.
    MCP      a name followed by "(" is a live tool. A deprecated tool named
             anywhere fails unless allowed.
    CLI      `zebracat <word> [<word>]` in code is a command in the CLI list.
    Coverage every live, non-deprecated MCP tool is named in a skill folder,
             or listed in scripts/not-covered.txt with a reason.
    Catalog  every skill in the catalog is a folder with a SKILL.md, and
             every such folder is in the catalog.

Allowed old names live in scripts/names-allow.txt as "<file> <name>" lines.
Prints "file:line  what  why" for each finding and exits 1 if there is any.
Standard library only, and no regular expressions: text is split on
backticks and whitespace.
"""

import argparse
import json
import os
import sys
import urllib.request

DEFAULTS = {
    "openapi": "https://api.zebracat.ai/docs/openapi.json",
    "tools": "https://api.zebracat.ai/api/v1/public/mcp/tools",
    "cli": "https://raw.githubusercontent.com/zebracatai/zebracat-cli/main/cmd/testdata/golden/commands_list.json",
    "catalog": "https://mcp.zebracat.ai/skills.json",
}

METHODS = ("GET", "POST", "PUT", "PATCH", "DELETE")
API_URL = "https://api.zebracat.ai/api/"
API_PREFIXES = ("/api/v1/public", "/api/public")
SKIP_DIRS = {".git", "node_modules", "dist", "scripts", ".agents", "_install_test", "_ghskill_test"}
SKIP_FILES = {"CHANGELOG.md"}
LOWER = set("abcdefghijklmnopqrstuvwxyz")
IDENT = LOWER | set("0123456789_")
CLI_WORD = LOWER | set("-")
PATH_CHARS = LOWER | set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-/{}<>.:")
EDGE_PUNCT = "`'\".,;:!?()[]*|\\"


# ---------------------------------------------------------------- inputs

def load_json(source):
    """Read JSON from a URL or a local file."""
    if source.startswith("http://") or source.startswith("https://"):
        req = urllib.request.Request(source, headers={"User-Agent": "zebracat-skills-check/1"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    with open(source, encoding="utf-8") as fh:
        return json.load(fh)


def norm_path(path):
    """Drop the API prefix, a query string and a trailing slash."""
    for cut in ("?", "#"):
        if cut in path:
            path = path.split(cut, 1)[0]
    for prefix in API_PREFIXES:
        if path == prefix or path.startswith(prefix + "/"):
            path = path[len(prefix):]
            break
    if len(path) > 1:
        path = path.rstrip("/")
    return path


def is_var(segment):
    return (segment.startswith("{") and segment.endswith("}")) or (
        segment.startswith("<") and segment.endswith(">")) or segment.startswith(":")


def load_operations(schema):
    """[(method, segments, deprecated)] for every operation."""
    ops = []
    for path, item in schema.get("paths", {}).items():
        segs = norm_path(path).strip("/").split("/")
        for method, op in item.items():
            if method.upper() in METHODS and isinstance(op, dict):
                ops.append((method.upper(), segs, bool(op.get("deprecated"))))
    return ops


def load_tools(data):
    """{name: deprecated} for every MCP tool."""
    tools = data.get("tools", data) if isinstance(data, dict) else data
    out = {}
    for tool in tools:
        desc = (tool.get("description") or "").lstrip()
        out[tool["name"]] = bool(tool.get("deprecated")) or desc.lower().startswith("deprecated")
    return out


def load_cli(data):
    commands = data.get("commands", data) if isinstance(data, dict) else data
    return {c["name"] if isinstance(c, dict) else c for c in commands}


def load_catalog(data):
    skills = data.get("skills", []) if isinstance(data, dict) else data
    return [s["name"] if isinstance(s, dict) else s for s in skills]


def read_pairs(path):
    """Lines of "<first> <rest>"; blank lines and # comments skipped."""
    pairs = []
    if not os.path.exists(path):
        return pairs
    with open(path, encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            pairs.append((lineno, parts[0], parts[1] if len(parts) > 1 else ""))
    return pairs


# ---------------------------------------------------------------- scanning

def md_files(root):
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name.endswith(".md") and name not in SKIP_FILES:
                found.append(os.path.relpath(os.path.join(dirpath, name), root))
    return found


def code_lines(text):
    """Yield (lineno, line, spans) where spans is the code on that line:
    the whole line inside a fenced block, else each inline code span."""
    in_fence = False
    for lineno, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            yield lineno, line, []
            continue
        if in_fence:
            yield lineno, line, [line]
        else:
            yield lineno, line, line.split("`")[1::2]


def clean(token):
    return token.strip(EDGE_PUNCT)


def identifiers(text):
    """Bare identifiers in text: tokens split on backticks and whitespace,
    then on characters that cannot be in a tool name."""
    out = []
    for token in text.replace("`", " ").split():
        word = ""
        for ch in token + " ":
            if ch in IDENT:
                word += ch
            else:
                if word:
                    out.append(word)
                word = ""
    return out


def call_names(text):
    """Names written as `name(` - a tool call."""
    out = []
    for token in text.replace("`", " ").split():
        pieces = token.split("(")
        for before in pieces[:-1]:
            name = ""
            for ch in reversed(before):
                if ch in IDENT:
                    name = ch + name
                else:
                    break
            if "_" in name and name.strip("_") and name[0] in LOWER:
                out.append(name)
    return out


def path_token(token):
    """Keep the leading run of path characters ("/videos {..." -> "/videos")."""
    out = ""
    for ch in token:
        if ch in PATH_CHARS or ch in "?=&":
            out += ch
        else:
            break
    return out.rstrip(".,:;")


def path_matches(doc_segs, live_segs):
    if len(doc_segs) != len(live_segs):
        return False
    for doc, live in zip(doc_segs, live_segs):
        if is_var(live):
            continue
        if is_var(doc) or doc != live:
            return False
    return True


class Checker:
    def __init__(self, root, ops, tools, cli, catalog, allow, not_covered):
        self.root = root
        self.ops = ops
        self.tools = tools
        self.cli = cli
        self.cli_groups = {c.split()[0] for c in cli}
        self.catalog = catalog
        self.allow = allow  # set of (file, name)
        self.not_covered = not_covered  # [(lineno, name, reason)]
        self.findings = []

    def add(self, where, what, why):
        self.findings.append((where, what, why))

    def allowed(self, rel, name):
        return (rel, name) in self.allow

    # REST
    def check_path(self, rel, lineno, method, raw):
        path = norm_path(raw)
        segs = path.strip("/").split("/")
        if segs == [""]:
            return  # the base URL itself
        hits = [op for op in self.ops if path_matches(segs, op[1]) and (method is None or op[0] == method)]
        label = (method + " " if method else "") + raw
        if not hits:
            why = "no such operation in the live API" if method else "no such path in the live API"
            self.add(f"{rel}:{lineno}", label, why)
        elif all(op[2] for op in hits) and not self.allowed(rel, path):
            self.add(f"{rel}:{lineno}", label, "deprecated operation (allow it in scripts/names-allow.txt)")

    def scan_rest_spans(self, rel, lineno, code):
        tokens = code.split()
        for i, tok in enumerate(tokens[:-1]):
            if tok in METHODS and tokens[i + 1].startswith("/"):
                raw = path_token(tokens[i + 1])
                if raw and not raw.startswith(API_URL):
                    self.check_path(rel, lineno, tok, raw)

    def scan_urls(self, rel, lineno, line):
        for tok in line.replace("`", " ").split():
            tok = tok.strip("\"'()<>[],;\\")
            if tok.startswith(API_URL):
                raw = path_token(tok[len("https://api.zebracat.ai"):])
                self.check_path(rel, lineno, None, raw)

    # MCP
    def scan_mcp(self, rel, lineno, line):
        for name in call_names(line):
            if name not in self.tools:
                self.add(f"{rel}:{lineno}", name + "(", "no such MCP tool")
        for name in sorted(set(identifiers(line))):
            if self.tools.get(name) and not self.allowed(rel, name):
                self.add(f"{rel}:{lineno}", name, "deprecated MCP tool (allow it in scripts/names-allow.txt)")

    # CLI
    def scan_cli(self, rel, lineno, code):
        tokens = code.split()
        for i, tok in enumerate(tokens):
            if tok != "zebracat":
                continue
            w1 = clean(tokens[i + 1]) if i + 1 < len(tokens) else ""
            w2 = clean(tokens[i + 2]) if i + 2 < len(tokens) else ""
            if not w1 or not set(w1) <= CLI_WORD or w1.startswith("-"):
                continue  # a flag, a placeholder, a URL, or nothing
            if w2 and set(w2) <= CLI_WORD and not w2.startswith("-") and f"{w1} {w2}" in self.cli:
                continue
            if w1 in self.cli:
                continue
            if w1 in self.cli_groups and (not w2 or not set(w2) <= CLI_WORD or w2.startswith("-")):
                continue  # `zebracat post` or `zebracat voice <noun>`
            shown = f"zebracat {w1} {w2}".strip() if w1 in self.cli_groups else f"zebracat {w1}"
            self.add(f"{rel}:{lineno}", shown, "no such CLI command")

    def run(self):
        named_in_skills = set()
        for rel in md_files(self.root):
            with open(os.path.join(self.root, rel), encoding="utf-8") as fh:
                text = fh.read()
            in_skill = rel.split(os.sep)[0].startswith("zebracat-")
            for lineno, line, spans in code_lines(text):
                for code in spans:
                    self.scan_rest_spans(rel, lineno, code)
                    self.scan_cli(rel, lineno, code)
                self.scan_urls(rel, lineno, line)
                self.scan_mcp(rel, lineno, line)
            if in_skill:
                named_in_skills.update(identifiers(text))

        live = {n for n, dep in self.tools.items() if not dep}
        listed = {}
        for lineno, name, reason in self.not_covered:
            listed[name] = lineno
            where = f"scripts/not-covered.txt:{lineno}"
            if name not in live:
                self.add(where, name, "not a live MCP tool; remove the line")
            elif name in named_in_skills:
                self.add(where, name, "a skill names it now; remove the line")
            elif not reason:
                self.add(where, name, "give a reason after the name")
        for name in sorted(live - named_in_skills - set(listed)):
            self.add("(coverage)", name, "live MCP tool no skill names; cover it or add it to scripts/not-covered.txt")

        folders = {d for d in os.listdir(self.root)
                   if os.path.isfile(os.path.join(self.root, d, "SKILL.md"))}
        for slug in self.catalog:
            if slug not in folders:
                self.add("(catalog)", slug, "in skills.json but no folder with a SKILL.md")
        for slug in sorted(folders - set(self.catalog)):
            self.add("(catalog)", slug, "skill folder missing from skills.json")
        return self.findings


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(description="Check that the skills only name live API, MCP and CLI names.")
    parser.add_argument("--root", default=os.path.dirname(here), help="repo root (default: the parent of scripts/)")
    for key, url in DEFAULTS.items():
        parser.add_argument("--" + key, default=url, help=f"URL or file (default {url})")
    parser.add_argument("--allow", default=os.path.join(here, "names-allow.txt"))
    parser.add_argument("--not-covered", default=os.path.join(here, "not-covered.txt"))
    args = parser.parse_args(argv)

    checker = Checker(
        root=args.root,
        ops=load_operations(load_json(args.openapi)),
        tools=load_tools(load_json(args.tools)),
        cli=load_cli(load_json(args.cli)),
        catalog=load_catalog(load_json(args.catalog)),
        allow={(f, n) for _, f, n in read_pairs(args.allow)},
        not_covered=read_pairs(args.not_covered),
    )
    findings = checker.run()
    for where, what, why in findings:
        print(f"{where}  {what}  {why}")
    if findings:
        print(f"\n{len(findings)} finding(s).", file=sys.stderr)
        return 1
    print("check_names: all names are live.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
