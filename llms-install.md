# Install the Zebracat MCP server (for Cline and other AI agents)

These steps are for an AI agent that is setting up Zebracat for its user. Zebracat is a **remote** MCP server: there is nothing to download, build or run, and no API key to paste.

- URL: `https://mcp.zebracat.ai/mcp`
- Transport: Streamable HTTP
- Sign-in: OAuth 2.1 in the browser (dynamic client registration, PKCE). The user signs in to their own Zebracat account, and videos use that account's plan credits.

## 1. Add the server

Add this entry to the MCP settings file (in Cline: MCP Servers → Remote Servers, or **Configure MCP Servers** to edit `cline_mcp_settings.json`). Keep any servers already there.

```json
{
  "mcpServers": {
    "zebracat": {
      "type": "streamableHttp",
      "url": "https://mcp.zebracat.ai/mcp",
      "disabled": false
    }
  }
}
```

Set `"type": "streamableHttp"` explicitly: without it Cline uses the older SSE transport, which this server does not serve.

## 2. Sign in

The first connection answers `401` with the sign-in details, which is expected. In Cline, open MCP Servers, find `zebracat` and press **Authorize** (OAuth). A browser tab opens at zebracat.ai; the user signs in (or creates a free account) and presses **Allow**. The server then shows as connected with its tools.

Do not ask the user for a password or an API key in chat. If the browser does not open, give the user the link the client shows.

## 3. Check it works

Call the `get_balance` tool (free). It returns the user's credits and what their plan includes. If it lists the tools but `get_balance` fails with an auth error, run the Authorize step again.

## 4. First video

Ask the user what the video is about, then call `plan_video` with their words. Planning is free and shows the price; nothing is charged until the user confirms and `generate_video` runs.

## Skills (optional)

For guided video workflows in the agent (plan first, pick voices, brand kits, translation), the skills in this repo add instructions on top of the MCP server:

```bash
npx skills add zebracatai/skills
```

## If something fails

- `401` after signing in: the sign-in did not finish; press Authorize again.
- `402` on `generate_video`: the account is out of credits; the error carries a top-up or upgrade link to show the user (`buy_credits` answers the same page with the pack that covers the shortfall).
- A problem with Zebracat itself: `send_feedback` sends it to the team with the video attached and answers a reference.
- Server shows "SSE error" or never connects: the `type` is missing or is not `streamableHttp` (there is no SSE endpoint).

More: [README](./README.md), [INSTALL.md](./INSTALL.md), help at support@zebracat.ai.
