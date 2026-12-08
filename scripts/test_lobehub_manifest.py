#!/usr/bin/env python3
"""Offline tests for lobehub_manifest.py: python3 scripts/test_lobehub_manifest.py"""

import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import lobehub_manifest  # noqa: E402

# The shape of https://mcp.zebracat.ai/.well-known/mcp/server-card.json, cut to one item each.
CARD = {
    "serverInfo": {
        "name": "Zebracat",
        "title": "Zebracat",
        "version": "2026.12.04.1",
        "description": "Plan and make short AI videos.",
        "websiteUrl": "https://www.zebracat.ai",
    },
    "iconUrl": "https://mcp.zebracat.ai/icon-512.png",
    "authentication": {"required": True, "schemes": ["oauth2"]},
    "tools": [
        {
            "name": "plan_video",
            "title": "Plan a video",
            "description": "Plan a video from the user's words.",
            "inputSchema": {"type": "object", "properties": {"brief": {"type": "string"}}, "required": ["brief"]},
            "annotations": {"readOnlyHint": False},
            "_meta": {"openai/outputTemplate": "ui://widget/plan.html"},
        }
    ],
    "prompts": [{"name": "make-video", "description": "Make a video.", "arguments": [{"name": "brief"}]}],
    "resources": [{"uri": "zebracat://docs/primer", "name": "primer", "mimeType": "text/markdown", "description": ""}],
}


class BuildTest(unittest.TestCase):
    def test_manifest_has_the_fields_lhm_needs(self):
        manifest = lobehub_manifest.build(CARD)
        # lhm refuses a manifest without these (readPluginManifest), and publish needs a description.
        for field in ("identifier", "name", "version", "description"):
            self.assertTrue(manifest[field], field)
        self.assertEqual(manifest["identifier"], "zebracatai-skills")
        self.assertEqual(manifest["cloudEndpoint"], "https://mcp.zebracat.ai/mcp")
        self.assertEqual(manifest["version"], "2026.12.04.1")
        self.assertEqual(manifest["icon"], "https://mcp.zebracat.ai/icon-512.png")

    def test_tools_prompts_resources_keep_only_mcp_fields(self):
        manifest = lobehub_manifest.build(CARD)
        self.assertEqual(
            manifest["tools"],
            [
                {
                    "name": "plan_video",
                    "title": "Plan a video",
                    "description": "Plan a video from the user's words.",
                    "inputSchema": CARD["tools"][0]["inputSchema"],
                    "annotations": {"readOnlyHint": False},
                }
            ],
        )
        self.assertEqual(manifest["prompts"], [CARD["prompts"][0]])
        # An empty description is dropped, not sent as "".
        self.assertEqual(
            manifest["resources"], [{"uri": "zebracat://docs/primer", "name": "primer", "mimeType": "text/markdown"}]
        )

    def test_the_registry_icon_wins_over_the_card_icon(self):
        icon = lobehub_manifest.registry_icon()
        self.assertTrue(icon and icon.startswith("https://"))
        self.assertEqual(lobehub_manifest.build(CARD, icon=icon)["icon"], icon)

    def test_a_card_without_tools_is_refused(self):
        with self.assertRaises(ValueError):
            lobehub_manifest.build({**CARD, "tools": []})

    def test_committed_manifest_matches_the_builder(self):
        # lhm.plugin.json in the repo is this script's output: same identifier, endpoint and tool fields.
        with open(lobehub_manifest.OUT, encoding="utf-8") as fh:
            committed = json.load(fh)
        self.assertEqual(committed["identifier"], lobehub_manifest.IDENTIFIER)
        self.assertEqual(committed["cloudEndpoint"], lobehub_manifest.ENDPOINT)
        self.assertEqual(committed["icon"], lobehub_manifest.registry_icon())
        self.assertGreater(len(committed["tools"]), 0)
        for tool in committed["tools"]:
            self.assertLessEqual(set(tool), set(lobehub_manifest.TOOL_KEYS), tool["name"])


if __name__ == "__main__":
    unittest.main()
