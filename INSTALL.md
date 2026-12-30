# Install Zebracat Skills

The repo ships *ten* skills you can install:

- **`zebracat-video`** — the flagship producer: idea / script / URL / reference video → finished video (also motion graphics, music, trending ideas, posting)
- **`zebracat-avatar`** — set up a person or character to reuse in AI videos, with a voice and new looks
- **`zebracat-voice`** — browse and preview voices in 170+ languages, or clone one; pick a tone
- **`zebracat-brand`** — set up and reuse a brand kit (name, logo, colors, fonts, tone)
- **`zebracat-swap`** — Character Swap: your character in place of the person in a clip (paid plans)
- **`zebracat-brainrot`** — viral short-form (subway-surfers / minecraft-parkour / italian-brainrot)
- **`zebracat-translate`** — dub existing videos into 25+ languages with captions
- **`zebracat-workflows`** — videos on a schedule: plan a week, drafts and approvals, auto-approve
- **`zebracat-media`** — one thing with no plan: an image, a clip, music, a sound effect, a photo that speaks
- **`zebracat-repurpose`** — rework a video you have: clips, captions, reframe, transcribe, filler removal

Most people start with `zebracat-video`. The others chain into it: `zebracat-avatar` and `zebracat-voice` produce a character and a `voice_id` that `zebracat-video` casts; `zebracat-brand` supplies a reusable brand kit; `zebracat-swap` puts a character into an existing clip; `zebracat-translate` localizes finished videos; `zebracat-brainrot` is a fast lane for viral shorts; `zebracat-workflows` makes videos on a schedule; `zebracat-media` and `zebracat-repurpose` make one-off media and rework videos you have.

**Quickest:** the README has [one install line per client](./README.md#install--one-line-for-your-client) (Claude Code, Claude.ai, Cursor, Codex, Gemini CLI, OpenClaw, ChatGPT), with the sign-in for each. The options below are the same installs, one by one.

## Option 1 — `npx skills` (easiest)

The [Vercel Labs `skills` CLI](https://github.com/vercel-labs/skills) installs directly from GitHub — no clone, no local config. It detects your agent and writes to the right directory.

All ten skills:
```bash
npx skills add zebracatai/skills
```

A single skill:
```bash
npx skills add zebracatai/skills --skill zebracat-video
```

Target a specific agent with `-a` (`claude-code`, `cursor`, `codex`, `gemini-cli`, `openclaw`), or install globally (user scope, every project) with `-g`:
```bash
npx skills add zebracatai/skills -a openclaw
npx skills add zebracatai/skills -g
```

## Option 2 — `gh skill install` (works across 12+ agents)

With [GitHub CLI](https://cli.github.com) v2.90+, this is a portable install. `gh skill` writes to the right directory for your agent automatically (Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, and more):

```bash
gh skill install zebracatai/skills zebracat-video
gh skill install zebracatai/skills zebracat-avatar
gh skill install zebracatai/skills zebracat-voice
gh skill install zebracatai/skills zebracat-brand
gh skill install zebracatai/skills zebracat-swap
gh skill install zebracatai/skills zebracat-brainrot
gh skill install zebracatai/skills zebracat-translate
gh skill install zebracatai/skills zebracat-workflows
gh skill install zebracatai/skills zebracat-media
gh skill install zebracatai/skills zebracat-repurpose
```

Project scope (current repo only) is the default. For user scope (every project on this machine), add `--scope user`. Pin to a release tag for reproducibility, e.g. `zebracat-video@v1.4.0 --pin`.

## Option 3 — OpenClaw

```bash
npx skills add zebracatai/skills -a openclaw
```

Installs all ten skills into OpenClaw's skills directory. A git clone works too (Option 4).

One skill from [ClawHub](https://clawhub.ai/zebracat), run in your OpenClaw workspace (it installs into `skills/` there):

```bash
npx clawhub install zebracat/zebracat-video
```

## Option 4 — Git clone

Clone into your agent's skills directory:

**Claude Code** — clone anywhere, then install the clone as a plugin (Claude Code loads only skills one folder deep in `~/.claude/skills/`, so a clone there gives no commands):
```bash
git clone https://github.com/zebracatai/skills.git ~/zebracat-skills
claude plugin marketplace add ~/zebracat-skills
claude plugin install zebracat@zebracat
```

**OpenClaw** (default: `~/.openclaw/skills/zebracat-skills`):
```bash
git clone https://github.com/zebracatai/skills.git ~/.openclaw/skills/zebracat-skills
```

> Not sure where your skills directory is? Ask your agent: *"Where is your skills directory?"*

## Option 5 — Claude Code plugin

Installs all ten skills and the Zebracat MCP server config in one step. Inside Claude Code:

```
/plugin marketplace add zebracatai/skills
/plugin install zebracat@zebracat
```

Or from your shell:
```bash
claude plugin marketplace add zebracatai/skills
claude plugin install zebracat@zebracat
```

Run `/mcp` once to sign in to Zebracat (OAuth, your plan credits).

## Option 6 — Gemini CLI extension

Connects the Zebracat MCP server to [Gemini CLI](https://github.com/google-gemini/gemini-cli) in one step:

```bash
gemini extensions install https://github.com/zebracatai/skills
```

Restart Gemini CLI. The first Zebracat call opens your browser to sign in (OAuth, your plan credits). The extension adds the MCP server only; for the skills themselves, add `npx skills add zebracatai/skills -a gemini-cli` (Option 1) or Option 2.

## Option 7 — Claude.ai and Claude Desktop

1. Customize → Connectors → Add custom connector, URL `https://mcp.zebracat.ai/mcp`, and sign in.
2. Optional, for the skills themselves: download a skill zip (one per skill, `zebracat-video.zip` and so on) from the [latest release](https://github.com/zebracatai/skills/releases/latest) and upload it in Claude's Skills settings.

## ChatGPT

Zebracat is an [official ChatGPT app](https://chatgpt.com/plugins/plugin_asdk_app_6b0861a8721c8191b8894f489ac1f6a7?open_in_app) with the same tools; open it and sign in. Skills do not apply in ChatGPT.

## Using the skills

Type the skill's command in Claude Code, or just ask ("make a 30-second video about …"):

`/zebracat-video`, `/zebracat-swap`, `/zebracat-avatar`, `/zebracat-voice`, `/zebracat-brand`, `/zebracat-brainrot`, `/zebracat-translate`, `/zebracat-workflows`, `/zebracat-media`, `/zebracat-repurpose`

These work with every install option above. A plugin install (Option 4 for Claude Code, or Option 5) also lists them under the plugin's name, as `/zebracat:zebracat-video` and so on; both forms run the same skill.

## Sign in

The skills auto-detect a transport at runtime. The full ladder lives in [CLAUDE.md](./CLAUDE.md); the short version:

| Priority | Mode | Trigger | Billing |
|----------|------|---------|---------|
| 1 | **CLI / REST (API key)** | `ZEBRACAT_API_KEY` is set | Pay-as-you-go |
| 2 | **MCP (OAuth)** | MCP tools visible AND no API key | Zebracat plan credits |
| 3 | **CLI (signed in)** | No API key, no MCP, `zebracat login` done | Zebracat plan credits |

**The rule:** if `ZEBRACAT_API_KEY` is set, the skills use the CLI (or REST) with it. Otherwise they prefer MCP via OAuth, then the CLI signed in with your Zebracat account.

### MCP (zero-setup if you're on a Zebracat plan)

Connect the Zebracat remote MCP server to your agent — OAuth handles auth, calls use your existing plan credits. No key to manage.

- Endpoint: `https://mcp.zebracat.ai/mcp`
- Tool namespace: `mcp__zebracat__*`

Claude Code:
```bash
claude mcp add --transport http zebracat https://mcp.zebracat.ai/mcp
```

OpenClaw — add to `~/.openclaw/openclaw.json`:
```json
{
  "mcp": {
    "servers": {
      "zebracat": { "url": "https://mcp.zebracat.ai/mcp" }
    }
  }
}
```

The first call triggers an OAuth consent flow in your browser.

### CLI with your Zebracat account (plan credits)

```bash
curl -fsSL https://cli.zebracat.ai | bash
zebracat login          # opens your browser; press Allow
zebracat auth status    # "authenticated": true
```

On SSH, `zebracat login` prints a link to open on any device and asks for the code it shows.

### API key (pay-as-you-go, recommended for agents/CI)

Make a key at [studio.zebracat.ai/developers](https://studio.zebracat.ai/developers), then:

```bash
export ZEBRACAT_API_KEY=sk-your-key-here
```

Ephemeral (current shell only). To persist, add the `export` line to your shell profile (`~/.zshrc`, `~/.bashrc`, or equivalent). If `ZEBRACAT_API_KEY` is set, the skills use the CLI (or REST). This is the most predictable setup for agent workflows.

Install the `zebracat` CLI with `curl -fsSL https://cli.zebracat.ai | bash` (the same script: `https://raw.githubusercontent.com/zebracatai/zebracat-cli/main/install.sh`). It reads the key from `ZEBRACAT_API_KEY`. The CLI pattern is `zebracat <noun> <verb>`; output is JSON on stdout (`--human` for tables). Verify with `zebracat auth status`.

## First Run

Paste this to your agent — it finds the right paths automatically:

> Install the Zebracat Skills: run `npx skills add zebracatai/skills` (or clone https://github.com/zebracatai/skills.git into your skills directory — find it with your config, or ask if unsure). Then connect the Zebracat MCP server at https://mcp.zebracat.ai/mcp, or install the Zebracat CLI and let me run `zebracat login`, or if I have a Zebracat API key, `export ZEBRACAT_API_KEY=sk-…`. Then use zebracat-video to make a 30-second vertical video about [topic] — ask me anything first.
