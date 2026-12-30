# CLAUDE.md — Zebracat Skills

## What This Is

The Zebracat Skills. Ten independent, self-contained skills for AI video generation:

- **zebracat-video** — idea / script / URL / reference video → finished video (also motion graphics, music, ideas from trending videos, posting). The flagship producer. Consumes characters from zebracat-avatar and voices from zebracat-voice.
- **zebracat-avatar** — set up a person or character to reuse: they appear in AI videos, cast from their picture and speaking with lip-sync. Output (an `AVATAR-<NAME>.md` state file) is reused by zebracat-video.
- **zebracat-voice** — browse, preview, and clone voices; pick a tone. Output (a `voice_id`) is reused by zebracat-video and zebracat-avatar.
- **zebracat-brand** — set up and manage a reusable brand kit (name, logo, colors, fonts, tone). Reused by zebracat-video so videos come out on-brand.
- **zebracat-swap** — Character Swap: a character in place of the main person in a clip (consent, paid plans, quote first).
- **zebracat-brainrot** — viral short-form (subway-surfers / minecraft-parkour / italian-brainrot / general). A specialized fast lane over zebracat-video.
- **zebracat-translate** — existing video → dubbed video in another language with captions. Independent of the others.
- **zebracat-workflows** — videos on a schedule: list, create, plan a week, drafts and approvals, auto-approve, run, pause, resume. Asks before anything spends or posts.
- **zebracat-media** — one thing with no plan: an image, a clip, a music track, a sound effect, a photo that speaks, new words in a video. Quoted first, then made, then read back.
- **zebracat-repurpose** — rework a video the user already has: clips, captions, reframe, transcribe, filler-word removal, virality score, reaction hook.

Each skill ships its own bundle of references so it installs cleanly via `npx skills`, `gh skill install`, a plugin manifest, or direct git clone.

## Architecture

```
zebracat-skills/
├── CLAUDE.md                   # This file. Runtime contract, transport ladder, hard rules.
├── INSTALL.md                  # Human-facing installation guide
├── INSTALL_FOR_AGENTS.md       # Canonical agent-driven install spec
├── README.md                   # Public-facing description
├── CONTRIBUTING.md             # PR workflow
├── CHANGELOG.md
├── LICENSE
├── VERSION
├── .mcp.json + mcp.json        # MCP server config (root-level, used by plugin manifests)
├── .claude-plugin/             # Claude Code / OpenClaw plugin manifest + marketplace
├── .codex-plugin/              # Codex plugin manifest
├── .cursor-plugin/             # Cursor plugin manifest
├── gemini-extension.json       # Gemini CLI extension (connects the MCP server)
├── server.json                 # MCP Registry entry (ai.zebracat/zebracat → https://mcp.zebracat.ai/mcp)
├── assets/logo.svg             # Plugin logo (the Cursor manifest's `logo`)
├── scripts/
│   ├── update-check.sh         # Opt-in version-check shell script
│   ├── check_names.py          # Names in the files must be live API paths, MCP tools, CLI commands
│   ├── test_check_names.py     # Offline tests for it (fixtures in testdata/)
│   ├── check_skills.py         # Front matter per spec, 300 lines, self-contained, MCP prefixes, words
│   ├── test_check_skills.py    # Offline tests for it
│   ├── readme_table.py         # README category table from GET /capabilities (between markers)
│   ├── test_readme_table.py    # Offline tests for it
│   ├── capabilities.json       # Snapshot of GET /capabilities the table is made from (--refresh)
│   ├── package.sh              # dist/<skill>.zip per skill, for Claude.ai upload and the release
│   ├── names-allow.txt         # Old names a file may mention on purpose
│   └── not-covered.txt         # Live MCP tools no skill names yet, with a reason
├── zebracat-video/             # Flagship producer skill
│   ├── SKILL.md
│   └── references/
│       ├── prompt-craft.md
│       ├── video-types.md
│       ├── styles.md
│       ├── troubleshooting.md
│       ├── ad-variants.md      # Several ad versions from a product page
│       ├── edit-after.md       # Changing a video already made
│       └── posting.md          # Posting to social accounts
├── zebracat-avatar/            # A person or character for AI videos
│   ├── SKILL.md
│   └── references/
│       ├── avatar-selection.md
│       └── troubleshooting.md
├── zebracat-voice/             # Voice browse + clone
│   ├── SKILL.md
│   └── references/
│       ├── voice-cloning.md
│       └── tones.md
├── zebracat-brand/             # Brand kit (logo, colors, fonts, tone)
│   ├── SKILL.md
│   └── references/
│       └── brand-kit.md
├── zebracat-swap/              # Character Swap
│   └── SKILL.md
├── zebracat-brainrot/          # Viral short-form
│   ├── SKILL.md
│   └── references/
│       └── formats.md
├── zebracat-translate/         # Dubbing / localization
│   ├── SKILL.md
│   └── references/
│       └── languages.md
├── zebracat-workflows/         # Videos on a schedule
│   ├── SKILL.md
│   └── references/
│       └── workflows.md
├── zebracat-media/             # One image, clip, track or sound, with no plan
│   ├── SKILL.md
│   └── references/
│       └── media-tools.md
└── zebracat-repurpose/         # Rework a video the user already has
    ├── SKILL.md
    └── references/
        └── tools.md
```

*No root SKILL.md, no root references/.* The ten skills are independent. If shared docs drift between them, that's acceptable — each skill is internally consistent and authored independently.

## The 300-Line Rule

Each SKILL.md must stay under ~300 lines. Skill files are injected into EVERY prompt turn.

**What stays in SKILL.md:**
- Frontmatter (name, description, triggers, env requirements)
- Phase flow overview (what phases exist, when to enter each)
- Decision trees (transport detection, video-type selection, style selection)
- Critical rules that apply EVERY turn
- Short "Read references/X.md for details" pointers at each phase

**What moves to references/:**
- REST request/response shapes and full curl examples
- Step-by-step procedural instructions
- Classification tables and routing matrices
- Full prompt examples and style/voice galleries
- Error-handling patterns

**The test:** If removing a section from SKILL.md would NOT break the agent's ability to decide what to do next, it belongs in references/. If it WOULD break decision-making, it stays.

## The Transport Ladder (read this once, pick one, never narrate it)

Every skill reaches Zebracat through exactly one of three transports. Detect at session start, pick one, and never mention the choice to the user.

### 1. MCP (OAuth) — PREFERRED for end users

If the Zebracat MCP tools are available (a tool named `create_video` from the Zebracat server, under any prefix), use them. OAuth on first call (browser consent) — **no API key needed**, and calls bill against the user's normal Zebracat plan credits.

- Server: `https://mcp.zebracat.ai/mcp`
- Tool names depend on how the server was added: `mcp__zebracat__*` (`claude mcp add … zebracat`), `mcp__plugin_zebracat_zebracat__*` (the Claude Code plugin), `mcp__claude_ai_Zebracat__*` (the claude.ai connector).
- Skills declare all three in `allowed-tools` in frontmatter.

### 2. CLI — the `zebracat` binary

If the `zebracat` binary is installed and `zebracat auth status` answers `"authenticated": true`, use it (the command exits 0 either way, so read the answer). Auth is the user's Zebracat account (`zebracat login`, in the browser; spends plan credits) or an API key (pay-as-you-go): the `ZEBRACAT_API_KEY` env var, or a key saved with `zebracat login --with-api-key`. The user runs `zebracat login` in their own terminal: without a terminal it waits for an API key on stdin and never opens the browser. On SSH it prints a link and asks for the code the page shows. Never ask for a password or a key in the chat.

- Pattern: `zebracat <noun> <verb>` — e.g. `zebracat video create`, `zebracat voice list`.
- Output: JSON on stdout (add `--human` for tables). Add `--wait` on creation commands to block until completion.

### 3. REST API — direct HTTP

When neither MCP nor CLI is present, call the public REST API directly.

- Base: `https://api.zebracat.ai/api/v1/public/`
- Auth header: `X-API-KEY: sk-...` (pay-as-you-go) **or** `Authorization: Bearer <oauth-token>` (account credit).

### Hard rule (decides MCP vs CLI/REST)

> **If `ZEBRACAT_API_KEY` is set, prefer the CLI/REST path with it. Otherwise prefer MCP OAuth.**

Detection order, in full:

1. **CLI (API key)** — `ZEBRACAT_API_KEY` is set AND `zebracat` CLI works → CLI with the key (pay-as-you-go). The API key is an explicit signal the user wants direct/billed access; it short-circuits MCP.
2. **REST (API key)** — `ZEBRACAT_API_KEY` is set AND no CLI → direct REST with `X-API-KEY`.
3. **MCP (OAuth)** — no `ZEBRACAT_API_KEY` AND the Zebracat MCP tools are available (a tool named `create_video` from the Zebracat server, under any prefix) → MCP, plan credits. **This is the preferred end-user path.**
4. **CLI (signed in)** — no `ZEBRACAT_API_KEY` AND no MCP AND `zebracat auth status` answers `"authenticated": true` (signed in with `zebracat login`) → CLI, plan credits (a saved API key is pay-as-you-go).
5. **Neither** — tell the user once: *"To use this skill, connect the Zebracat MCP server (`https://mcp.zebracat.ai/mcp`) or install the Zebracat CLI (`curl -fsSL https://cli.zebracat.ai | bash`), then run `zebracat login` to sign in with your Zebracat account (spends plan credits) or set `ZEBRACAT_API_KEY` (spends API dollars)."*

**Never cross transports mid-session.** Read only the column for your detected transport in each SKILL.md's operation blocks. If something isn't exposed in your transport, tell the user — don't silently switch.

## Hard Rules (every skill, every turn)

1. **One transport, picked silently.** MCP vs CLI vs REST is an internal detail. Never say "switching to MCP" or "the CLI is broken."
2. **`ZEBRACAT_API_KEY` set ⇒ CLI/REST. Unset ⇒ MCP.** No exceptions.
3. **Be concise.** No task IDs, raw payloads, or status JSON dumped in chat. Report the result (video link, duration) not the plumbing.
4. **No internal jargon.** Never mention phase names ("Discovery", "Pre-Submit Gate") or transport names to the user.
5. **Polling is silent.** Background long jobs; speak only on completion, hard failure, or a single ">taking longer than usual" update after ~5 min.
6. **Don't batch-ask.** Ask one or two questions at a time, then wait. A request usually carries context you can infer ("30-second product launch" = duration + purpose + tone).
7. **Read workspace files before asking.** `AVATAR-<NAME>.md` and prior log lines hold reusable state. Check them first.
8. **Language awareness.** Detect the user's language from their first message; reply in it. Keep technical args (`video_type`, `aspect_ratio`, style/voice ids, mood enums) in English — they are API directives, not viewer-facing text.
9. **Append a JSONL log line per finished video** to `zebracat-video-log.jsonl` at the workspace root (timestamp, task_id, video_type, duration, status, topic). This is the skills' local learning log.

## Shared State

Skills communicate through plain-text state files at the workspace root:

- **`AVATAR-<NAME>.md`** — one per character. `zebracat-avatar` writes them (Appearance / Voice / Zebracat IDs); `zebracat-video` reads them and casts the person (an upload of kind `person`) with their voice.
- **`zebracat-video-log.jsonl`** — append-only log, one JSON line per finished video. Human-readable and machine-readable.

## API Conventions

- **MCP tool names ARE the API in MCP mode** (e.g. `create_video`, `get_video`, `quote_video`, `generate_video`, `list_voices`). Never shell out to `zebracat ...` in MCP mode. Older tools (`get_video_status`, `list_latest_videos`, `generate_script`, `list_prompt_styles`) and old names (`list_projects` → `list_videos`, `get_project` → `get_video`, `list_media` → `list_uploads`, `plan_video(idea)` → `plan_video(brief)`) are deprecated; the skills never call them. Old CLI names (`presets list`, `models list`, `video status`, `video languages`) keep working as aliases of `preset list`, `model list`, `video get`, `language list`; the skills use the new ones.
- **CLI uses `zebracat <noun> <verb>`** with `--help` on any subcommand as the reference. Never call REST in CLI mode.
- **REST is `https://api.zebracat.ai/api/v1/public/`** with `X-API-KEY` or `Authorization: Bearer`. Only used when neither MCP nor CLI is present.
- **Long jobs are async.** Submit, then either `--wait` (CLI) or poll `get_video(task_id)` / `zebracat video get <id>` and read `phase` (MCP `wait_s` holds the call until the phase changes; otherwise wait `poll_after_s`). Most videos finish in a few minutes; some take longer.
- **Agent docs:** `https://api.zebracat.ai/docs/llms.txt` and `https://api.zebracat.ai/docs/llms-full.txt` are generated from the live API; read them when a field or code is unclear.
- **`should_render` / `--render`** controls whether the pipeline renders the final MP4 or stops at an editable draft. Default to rendering only after the user has approved the plan, unless they asked to "just make it."

## Key Decisions (do not revisit without data)

1. **MCP is the default for end users** — zero key handling, bills plan credits. The API key path is for agents/CI/pay-as-you-go.
2. **`create_video` with only the user's words is the lowest-friction entry** — the plan picks media type, cast, voice, style and length when the user has no strong preference. Plan first (`auto_generate: false`), show the plan and the quote, generate on yes.
3. **Discover intent before generating.** Purpose, audience, platform→aspect, duration, tone, and language drive every downstream parameter.
4. **One topic per video.** Multi-topic requests become multiple videos.
5. **Approve the plan, then render.** Offer a draft/preview before spending render credits unless the user says "just generate."
6. **Characters are reusable.** Store the picture + `voice_id` in `AVATAR-<NAME>.md`; never re-create per video.
