#!/usr/bin/env python3
"""Write lhm.plugin.json, the LobeHub Marketplace manifest, from the live MCP server card.

    python3 scripts/lobehub_manifest.py               fetch the live card and rewrite lhm.plugin.json
    python3 scripts/lobehub_manifest.py --card FILE   build from a saved server card instead

LobeHub auto-indexed this repo as `zebracatai-skills` with no tools and a broken install,
because it found no MCP server here: the server is remote (https://mcp.zebracat.ai/mcp,
OAuth). Its CLI (`npx @lobehub/market-cli`, command `lhm`) builds this file with
`lhm plugin init --url ...`, but that call cannot sign in, and every Zebracat tool needs a
signed-in account. The public server card lists the same tools, prompts and resources
without a sign-in, so this script builds the file from it. Run it again when the tools
change, then `lhm plugin update` from the repo root.

The identifier stays `zebracatai-skills` (the entry LobeHub already made), so an owner of the
zebracatai GitHub org can claim it: `lhm github connect`, `lhm plugin claim zebracatai-skills`,
`lhm plugin update`. Standard library only.
"""

import argparse
import json
import os
import sys
import urllib.request

CARD_URL = "https://mcp.zebracat.ai/.well-known/mcp/server-card.json"
ENDPOINT = "https://mcp.zebracat.ai/mcp"
IDENTIFIER = "zebracatai-skills"
HOMEPAGE = "https://www.zebracat.ai/mcp"
AUTHOR = "Zebracat"
AUTHOR_URL = "https://www.zebracat.ai"
TAGS = ["video", "ai-video", "video-generation", "text-to-video", "voiceover", "captions", "social-media", "mcp"]

# The MCP fields LobeHub shows; anything else in the card (our own extensions) stays out.
TOOL_KEYS = ("name", "title", "description", "inputSchema", "outputSchema", "annotations")
PROMPT_KEYS = ("name", "title", "description", "arguments")
RESOURCE_KEYS = ("uri", "uriTemplate", "name", "title", "description", "mimeType")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "lhm.plugin.json")
SERVER_JSON = os.path.join(ROOT, "server.json")


def registry_icon():
    """The icon the official MCP Registry shows (server.json), so every directory shows the same logo."""
    with open(SERVER_JSON, encoding="utf-8") as fh:
        icons = json.load(fh).get("icons") or []
    return next((icon["src"] for icon in icons if icon.get("src")), None)


def _pick(item, keys):
    return {key: item[key] for key in keys if item.get(key) not in (None, "", [], {})}


def build(card, icon=None):
    """The manifest for a server card (the JSON at /.well-known/mcp/server-card.json)."""
    info = card.get("serverInfo") or {}
    tools = [_pick(tool, TOOL_KEYS) for tool in card.get("tools") or []]
    if not tools:
        raise ValueError("the server card lists no tools")
    for tool in tools:
        if not tool.get("name") or not tool.get("description"):
            raise ValueError(f"a tool has no name or description: {tool.get('name')!r}")
    return {
        "author": AUTHOR,
        "authorUrl": AUTHOR_URL,
        "cloudEndpoint": ENDPOINT,
        "description": info.get("description") or card.get("description"),
        "homepage": HOMEPAGE,
        "icon": icon or card.get("iconUrl"),
        "identifier": IDENTIFIER,
        "name": info.get("title") or info.get("name") or "Zebracat",
        "prompts": [_pick(prompt, PROMPT_KEYS) for prompt in card.get("prompts") or []],
        "resources": [_pick(resource, RESOURCE_KEYS) for resource in card.get("resources") or []],
        "tags": TAGS,
        "tools": tools,
        "version": info.get("version") or "0.1.0",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write lhm.plugin.json from the MCP server card.")
    parser.add_argument("--card", help="a saved server card (default: fetch the live one)")
    args = parser.parse_args(argv)
    if args.card:
        with open(args.card, encoding="utf-8") as fh:
            card = json.load(fh)
    else:
        request = urllib.request.Request(CARD_URL, headers={"User-Agent": "zebracat-skills/lobehub-manifest"})
        with urllib.request.urlopen(request, timeout=30) as resp:
            card = json.load(resp)
    manifest = build(card, icon=registry_icon())
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(
        f"wrote {os.path.relpath(OUT, ROOT)}: {manifest['name']} {manifest['version']}, "
        f"{len(manifest['tools'])} tools, {len(manifest['prompts'])} prompts, {len(manifest['resources'])} resources"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
