<div align="center">

# Zebracat Skills 🦓

[![Release](https://img.shields.io/github/v/release/zebracatai/skills?color=7c3aed)](https://github.com/zebracatai/skills/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-7c3aed)](LICENSE)
[![MCP Registry](https://img.shields.io/badge/MCP%20Registry-ai.zebracat%2Fzebracat-7c3aed)](https://registry.modelcontextprotocol.io/v0.1/servers?search=ai.zebracat)
[![Zebracat MCP connector](https://glama.ai/mcp/connectors/ai.zebracat/zebracat/badges/score.svg)](https://glama.ai/mcp/connectors/ai.zebracat/zebracat)
[![GitHub stars](https://img.shields.io/github/stars/zebracatai/skills?style=flat&color=7c3aed)](https://github.com/zebracatai/skills/stargazers)

<img src="assets/demo.gif" alt="Four short videos made with Zebracat: a product close-up, an anime-style animation, a street interview and a cinematic scene" width="688">

<sub>Example videos made with Zebracat.</sub>

</div>

AI agent skills for making video. Describe an idea — your agent writes the script, picks the style and voice, generates the footage, and hands back a finished video. AI video with people and characters who speak on camera, moving AI images, stock footage and viral Brainrot, plus voices in 170+ languages, voice cloning, dubbing into 25+ languages, videos on a schedule and one-off media (images, clips, music, captions, clips from a long video).

Works with Claude Code, Claude.ai, Cursor, Codex, Gemini CLI, OpenClaw and other AI agents.

```
"Make a 30-second vertical video about our product launch — energetic, cinematic.
 Use zebracat-video and ask me anything before you start."
→ figures out the platform + aspect → drafts a script → picks a style and voice
→ shows the plan and its price → generates the video on your yes → delivers the link
```

## Install — one line for your client

| Client | Install | Sign in |
|--------|---------|---------|
| **Claude Code** | `claude plugin marketplace add zebracatai/skills && claude plugin install zebracat@zebracat` | Run `/mcp` once and sign in to Zebracat |
| **Claude.ai, Claude Desktop** | Customize → Connectors → Add custom connector: `https://mcp.zebracat.ai/mcp`. Optional: upload a skill zip from the [latest release](https://github.com/zebracatai/skills/releases/latest) in Claude's Skills settings | In the connector |
| **Cursor** | `npx skills add zebracatai/skills -a cursor` | Add the MCP server ([one click](#cursor-the-mcp-server-in-one-click)), or the CLI with `zebracat login`, or set `ZEBRACAT_API_KEY` |
| **Codex** | `npx skills add zebracatai/skills -a codex` | Add the MCP server `https://mcp.zebracat.ai/mcp`, or the CLI with `zebracat login`, or set `ZEBRACAT_API_KEY` |
| **Gemini CLI** | `gemini extensions install https://github.com/zebracatai/skills` (the MCP server), then `npx skills add zebracatai/skills -a gemini-cli` (the skills) | The first Zebracat call opens your browser |
| **OpenClaw** | `npx skills add zebracatai/skills -a openclaw` | Add the MCP server, or the CLI with `zebracat login`, or set `ZEBRACAT_API_KEY` |
| **ChatGPT** | The [Zebracat app for ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b0861a8721c8191b8894f489ac1f6a7?open_in_app). Skills do not apply there; the app has the same tools | In the app |
| **Any other agent** | Paste: `Read https://raw.githubusercontent.com/zebracatai/skills/main/INSTALL_FOR_AGENTS.md and follow it.` | The agent asks you |

Only one skill? Add `--skill zebracat-video` to any `npx skills add` line. More options (`gh skill`, a git clone, the Cursor button) are under [Other ways to install](#other-ways-to-install).

### The MCP server alone, in one line

No skills, only the tools. Sign in with your Zebracat account on the first call.

| Client | Connect |
|--------|---------|
| **Claude Code** | `claude mcp add --transport http zebracat https://mcp.zebracat.ai/mcp`, then `/mcp` to sign in |
| **Cursor** | [Add Zebracat to Cursor](https://cursor.com/install-mcp?name=zebracat&config=eyJ1cmwiOiJodHRwczovL21jcC56ZWJyYWNhdC5haS9tY3AifQ%3D%3D) |
| **Codex** | `codex mcp add zebracat --url https://mcp.zebracat.ai/mcp`, then `codex mcp login zebracat` |

Also listed on the [official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=ai.zebracat), [Glama](https://glama.ai/mcp/connectors/ai.zebracat/zebracat), the [Gemini CLI extensions gallery](https://geminicli.com/extensions), [mcpservers.org](https://mcpservers.org) and [Grok Build Directory](https://grok-build.directory/plugins/zebracat). If these skills save you time, a ⭐ helps other people find them.

## Which one do I use?

- **Skills** teach your agent the flow: ask first, show the plan and its price, generate on a yes, deliver. They sit on top of the MCP server or the CLI: install the skills **and** one of the two.
- **MCP server** (`https://mcp.zebracat.ai/mcp`): the tools, signed in with your Zebracat account. Spends your plan's credits.
- **CLI** (`zebracat`): a shell command. Sign in with your Zebracat account (spends your plan's credits) or use an API key (spends API dollars).
- **REST API** (`https://api.zebracat.ai/api/v1/public`): for your own code, with an API key. Docs: [api.zebracat.ai/docs](https://api.zebracat.ai/docs), for agents [llms.txt](https://api.zebracat.ai/docs/llms.txt).
- **SDKs**: `pip install zebracat` (Python) and `npm i @zebracat/sdk` (Node), the same API with types.

Only using the terminal? The CLI ships its own skill: `zebracat-cli` in [zebracatai/zebracat-cli](https://github.com/zebracatai/zebracat-cli).

## First run

- **With the MCP server:** nothing to set up. The first Zebracat call opens your browser to sign in.
- **With the CLI:** `curl -fsSL https://cli.zebracat.ai | bash`, then `zebracat login` opens your browser to sign in with your Zebracat account.
- **With an API key:** make one at [studio.zebracat.ai/developers](https://studio.zebracat.ai/developers), then `export ZEBRACAT_API_KEY=sk-…`. Check it with `zebracat auth status` (CLI: `curl -fsSL https://cli.zebracat.ai | bash`) or `curl -sS https://api.zebracat.ai/api/v1/public/account -H "X-API-KEY: $ZEBRACAT_API_KEY"`.

If a key is there too, the key wins (pay-as-you-go). To use your plan's credits, leave `ZEBRACAT_API_KEY` unset.

Then try one of these. Each shows you the plan or the price first; nothing is spent before your yes.

| Skill | Try this first |
|-------|----------------|
| `/zebracat-video` | "Make a 30-second vertical video about three tips for better sleep." |
| `/zebracat-avatar` | "Set up a character called Maya from this photo, with a warm female voice: [photo link]" |
| `/zebracat-voice` | "Find me a calm, warm female voice in English for a meditation video." |
| `/zebracat-brand` | "Set up my brand: Lumen, colors #1A1A2E and #F5C518, here is our logo." |
| `/zebracat-swap` | "Put the character in this picture in place of the person in my clip: [clip link] [picture link]" |
| `/zebracat-brainrot` | "Make a subway-surfers brainrot short about five weird facts about octopuses." |
| `/zebracat-translate` | "Translate https://example.com/promo.mp4 into Spanish with captions." |
| `/zebracat-workflows` | "Make me a video every Monday, Wednesday and Friday about home coffee tips, and ask me before each one posts." |
| `/zebracat-media` | "Make me a square image of a sunlit kitchen at 6 am with steam rising from a coffee cup." |
| `/zebracat-repurpose` | "Cut this podcast into 5 vertical clips of under a minute: [YouTube link]" |

## What's Included

Ten skills that work standalone or chain together:

| Skill | What it does | Invoke |
|-------|--------------|--------|
| **zebracat-video** | Idea / script / URL / reference video → a plan with its price → finished video, including motion graphics; ideas from trending videos, music, and posting to your social accounts. The flagship producer. | `/zebracat-video` |
| **zebracat-avatar** | Set up a person or character to reuse in AI videos (from a photo, a saved character or a ready-made person), with a voice and new looks → `AVATAR-<NAME>.md`. | `/zebracat-avatar` |
| **zebracat-voice** | Browse and preview voices in 170+ languages, or clone one; pick a tone → `voice_id`. | `/zebracat-voice` |
| **zebracat-brand** | Set up and reuse a brand kit — name, logo, colors, fonts, tone. | `/zebracat-brand` |
| **zebracat-swap** | Character Swap: put your character in place of the person in a clip (paid plans). | `/zebracat-swap` |
| **zebracat-brainrot** | Viral short-form: subway-surfers / minecraft-parkour / italian-brainrot / general. | `/zebracat-brainrot` |
| **zebracat-translate** | Existing video → dubbed + captioned version in 25+ languages. | `/zebracat-translate` |
| **zebracat-workflows** | Videos on a schedule: plan a week, drafts and approvals, auto-approve, run, pause. | `/zebracat-workflows` |
| **zebracat-media** | One thing with no plan: an image, a clip, music, a sound effect, a photo that speaks. | `/zebracat-media` |
| **zebracat-repurpose** | Rework a video you have: clips, captions, reframe, transcribe, filler removal, virality score. | `/zebracat-repurpose` |

Type the command, or just ask ("make a 30-second video about …") and your agent picks the skill. In Claude Code the commands above work on every install path. A plugin install also lists them under the plugin's name, as `/zebracat:zebracat-video` and so on; both forms run the same skill.

## Other ways to install

### `npx skills` (no clone)

The [Vercel Labs `skills` CLI](https://github.com/vercel-labs/skills) installs straight from GitHub. It detects your agent; pick one with `-a` (`claude-code`, `cursor`, `codex`, `gemini-cli`, `openclaw`), or install for every project with `-g`:

```bash
npx skills add zebracatai/skills                            # all ten skills
npx skills add zebracatai/skills --skill zebracat-video     # just one
npx skills add zebracatai/skills -g                         # user scope, every project
```

### `gh skill install` (works across 12+ agents)

Requires [GitHub CLI](https://cli.github.com) v2.90+. Writes to the right directory for your agent automatically (Claude Code, Cursor, Codex, Gemini CLI, Copilot, and more — [agentskills.io](https://agentskills.io)):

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

### ClawHub (OpenClaw)

All ten skills are on [ClawHub](https://clawhub.ai/zebracat), one listing each. The command installs into `skills/` in the current folder, so run it in your OpenClaw workspace:

```bash
npx clawhub install zebracat/zebracat-video     # swap in any skill name from the list above
```

### Git clone

```bash
# Claude Code: clone anywhere, then install the clone as a plugin
git clone https://github.com/zebracatai/skills.git ~/zebracat-skills
claude plugin marketplace add ~/zebracat-skills && claude plugin install zebracat@zebracat
# OpenClaw
git clone https://github.com/zebracatai/skills.git ~/.openclaw/skills/zebracat-skills
```

Claude Code loads only skills one folder deep in `~/.claude/skills/`, so a clone there gives no commands; install the clone as a plugin as shown. After cloning, all ten skills are at `zebracat-video/SKILL.md`, `zebracat-avatar/SKILL.md`, `zebracat-voice/SKILL.md`, `zebracat-brand/SKILL.md`, `zebracat-swap/SKILL.md`, `zebracat-brainrot/SKILL.md`, `zebracat-translate/SKILL.md`, `zebracat-workflows/SKILL.md`, `zebracat-media/SKILL.md` and `zebracat-repurpose/SKILL.md`.

> Not sure where your skills directory is? Ask your agent: *"Where is your skills directory?"*

### Claude Code plugin, from inside Claude Code

```
/plugin marketplace add zebracatai/skills
/plugin install zebracat@zebracat
```

Installs all ten skills and connects the Zebracat MCP server. Run `/mcp` once to sign in to Zebracat (OAuth, your plan credits).

### Claude.ai skill zips

Each release carries one zip per skill (`zebracat-video.zip` and so on), made by `scripts/package.sh`. Upload the zip in Claude's Skills settings. Connect the MCP server too (the table above), so the skill has tools to call.

### Cursor: the MCP server in one click

[![Add Zebracat to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=zebracat&config=eyJ1cmwiOiJodHRwczovL21jcC56ZWJyYWNhdC5haS9tY3AifQ%3D%3D)

The button adds the Zebracat MCP server (`https://mcp.zebracat.ai/mcp`) to Cursor; the first Zebracat call opens your browser to sign in. The same link for Cursor itself: `cursor://anysphere.cursor-deeplink/mcp/install?name=zebracat&config=eyJ1cmwiOiJodHRwczovL21jcC56ZWJyYWNhdC5haS9tY3AifQ==`. Or add `{"mcpServers": {"zebracat": {"url": "https://mcp.zebracat.ai/mcp"}}}` to `~/.cursor/mcp.json`.

## Everything Zebracat does, by category

The same ten categories on every surface: the MCP server, the `zebracat` CLI, the REST API (paths under `https://api.zebracat.ai/api/v1/public`) and these skills. The table is generated from the API's own list, [`GET /capabilities`](https://api.zebracat.ai/api/v1/public/capabilities), by `scripts/readme_table.py`.

<!-- capabilities-table:begin (generated by scripts/readme_table.py; do not edit by hand) -->
| Category | What | MCP tools | CLI | REST | Skill |
|----------|------|-----------|-----|------|-------|
| **Videos** | Make a video; The plan; Edit a made video; Quote and generate; Read, list, cancel, download | `create_video`, `plan_ad_variants`, `get_ad_variants`, `plan_video`, `get_plan`, `edit_plan`, `chat_plan`, `undo_plan`, `get_video_edits`, `edit_video`, `undo_video_edit`, `get_edited_video`, `get_timeline`, `get_video_frames`, `answer_video_question`, `quote_video`, `generate_video`, `get_video`, `list_videos`, `cancel_video` | `video create`, `video from-link`, `video from-link status`, `create`, `plan show`, `plan edit`, `plan chat`, `plan undo`, `video edits`, `video edit`, `video answer`, `video quote`, `video price`, `video generate`, `video get`, `video list`, `video cancel`, `video download`, `video rename`, `video delete` | `POST /videos`, `POST /videos/from-link`, `GET /videos/from-link/{job_id}`, `GET /videos/{task_id}/plan`, `POST /videos/{task_id}/plan/edit`, `POST /videos/{task_id}/plan/chat`, `POST /videos/{task_id}/plan/undo`, `GET /videos/{task_id}/edits`, `POST /videos/{task_id}/edits`, `POST /videos/{task_id}/answer`, `GET /videos/{task_id}/quote`, `GET /video/price`, `POST /videos/{task_id}/generate`, `GET /videos/{task_id}`, `GET /videos`, `POST /videos/{task_id}/cancel`, `GET /videos/{task_id}/download`, `PUT /projects/{project_id}`, `DELETE /projects/{project_id}` | zebracat-video, zebracat-brainrot |
| **Remake a video** | Clone; Translate; Character swap | `clone_video`, `translate_video`, `swap_character`, `analyze_character_swap`, `get_character_swap_options`, `get_character_swap` | `video clone`, `video translate`, `swap`, `swap options`, `swap status` | `POST /video/clone`, `POST /video/translate`, `POST /character-swap`, `POST /character-swap/analyze`, `GET /character-swap/options`, `GET /character-swap/{job_id}` | zebracat-video, zebracat-translate, zebracat-swap |
| **Media tools** | Images and clips; Reframe; Upscale; Remove the background; Talking photo; Lip-sync; Reaction videos; Clips from a long video; Add captions; Video to text; Remove filler words; Music and sound effects; Media jobs; Virality score | `list_media_models`, `generate_image`, `generate_clip`, `reframe_video`, `create_avatar_video`, `lipsync_video`, `list_reactions`, `create_reaction_video`, `create_clips`, `add_captions`, `transcribe_media`, `remove_filler_words`, `generate_music`, `generate_sound_effect`, `get_media`, `score_virality` | `media models`, `media image`, `media clip`, `media reframe`, `media upscale`, `media remove-background`, `media avatar-talk`, `media lipsync`, `media reactions`, `media reaction`, `media clips`, `media captions`, `media transcribe`, `media remove-fillers`, `media music`, `media sound-effect`, `media get`, `media virality`, `video virality` | `GET /media/models`, `POST /images/generate`, `POST /clips/generate`, `POST /media/reframe`, `POST /media/upscale`, `POST /media/remove-background`, `POST /avatars/talk`, `POST /media/lipsync`, `GET /media/reactions`, `POST /media/reaction`, `POST /videos/clips`, `POST /media/captions`, `POST /media/transcribe`, `POST /media/remove-fillers`, `POST /audio/music`, `POST /audio/song`, `POST /audio/sound-effects`, `GET /media/{media_id}`, `POST /virality`, `GET /videos/{task_id}/virality` | zebracat-media, zebracat-repurpose |
| **Inspiration** | Viral videos | `search_inspiration`, `get_inspiration_transcript` | `inspiration search`, `inspiration transcript` | `GET /inspiration`, `GET /inspiration/{video_id}/transcript` | zebracat-video |
| **Catalogs** | Video types and models; Presets; Voices; Languages; Visual styles; Music; Brainrot backgrounds; Templates; Stock avatars | `list_video_types`, `list_video_models`, `list_presets`, `list_voices`, `list_languages`, `list_translate_languages`, `list_visual_styles`, `list_music`, `search_music`, `list_brainrot_backgrounds`, `list_templates`, `resolve_template`, `list_avatars` | `video types`, `model list`, `preset list`, `voice list`, `language list`, `language list --translate`, `style list`, `music list`, `music search`, `background list`, `template list`, `template resolve`, `avatar list` | `GET /video/types`, `GET /video/models`, `GET /video/presets`, `GET /voices`, `GET /video/languages`, `GET /video/translate/languages`, `GET /visual_styles`, `POST /music`, `POST /music/search`, `GET /video/backgrounds`, `GET /templates`, `POST /templates/resolve`, `GET /avatars` | zebracat-video, zebracat-voice, zebracat-avatar |
| **Library** | Uploads; Characters; Brand kits; Cloned voices; Designed voices; Own avatars; Own visual styles; Glossaries | `create_upload_link`, `list_uploads`, `list_characters`, `create_character`, `update_character`, `delete_character`, `list_brands`, `create_brand`, `update_brand`, `list_cloned_voices`, `clone_voice`, `delete_cloned_voice`, `create_avatar_from_image`, `list_avatar_looks`, `create_avatar_look`, `set_avatar_look`, `list_glossaries`, `create_glossary`, `update_glossary`, `delete_glossary` | `upload`, `upload list`, `character list`, `character create`, `character suggest`, `character get`, `character update`, `character delete`, `brand list`, `brand create`, `brand get`, `brand update`, `brand delete`, `voice clones`, `voice clone`, `voice design`, `voice design save`, `voice rename`, `voice delete`, `avatar clone`, `avatar clone status`, `avatar looks`, `avatar look create`, `avatar look use`, `avatar look delete`, `glossary list`, `glossary create`, `glossary get`, `glossary update`, `glossary delete` | `POST /uploads`, `POST /uploads/link`, `GET /uploads`, `PUT /uploads/link/{token}`, `GET /characters`, `POST /characters`, `POST /characters/suggest`, `GET /characters/{id}`, `PUT /characters/{id}`, `PATCH /characters/{id}`, `DELETE /characters/{id}`, `GET /brands`, `POST /brands`, `GET /brands/{pk}`, `PUT /brands/{pk}`, `PATCH /brands/{pk}`, `DELETE /brands/{pk}`, `PUT /brands`, `PATCH /brands`, `DELETE /brands`, `GET /voice/clone`, `POST /voice/clone`, `POST /voices/design`, `POST /voices/design/{media_id}/save`, `PATCH /voice/clone/{voice_id}`, `DELETE /voice/clone/{voice_id}`, `POST /avatars/clone`, `GET /avatars/clone/{avatar_id}`, `GET /avatars/{avatar_id}/looks`, `POST /avatars/{avatar_id}/looks`, `POST /avatars/{avatar_id}/looks/current`, `DELETE /avatars/{avatar_id}/looks/{look_id}`, `POST /visual_styles`, `PATCH /visual_styles`, `DELETE /visual_styles`, `GET /glossaries`, `POST /glossaries`, `GET /glossaries/{glossary_id}`, `PUT /glossaries/{glossary_id}`, `DELETE /glossaries/{glossary_id}` | zebracat-avatar, zebracat-brand, zebracat-voice, zebracat-translate |
| **Publish** | Social accounts; Posts | `list_social_accounts`, `schedule_post`, `list_scheduled_posts`, `get_post`, `cancel_post` | `post connect`, `post connected`, `post disconnect`, `post schedule`, `post list`, `post get`, `post edit`, `post cancel` | `POST /scheduling/connect`, `GET /scheduling/connected`, `POST /scheduling/disconnect`, `POST /scheduling/posts`, `GET /scheduling/posts/list`, `GET /scheduling/posts/{scheduling_id}`, `PATCH /scheduling/posts/{scheduling_id}`, `DELETE /scheduling/posts/{scheduling_id}` | zebracat-video |
| **Account** | Balance, prices and usage; API keys and top-up; Feedback; What this API offers | `get_balance`, `get_pricing`, `get_usage`, `buy_credits`, `send_feedback`, `rate_video` | `account show`, `account pricing`, `account usage`, `account usage --detail`, `commands` | `GET /account`, `GET /pricing`, `GET /credit/usage`, `GET /credit/usage/detail`, `GET /credit/purchase`, `POST /credit/purchase`, `GET /api_keys`, `POST /api_keys`, `POST /api_keys/reset`, `GET /api_keys/{key_id}`, `PATCH /api_keys/{key_id}`, `DELETE /api_keys/{key_id}`, `GET /mcp`, `GET /mcp/tools`, `GET /mcp/skills`, `GET /capabilities` | every skill (balance and price checks) |
| **Webhooks** | Endpoints | – | `webhook list`, `webhook create`, `webhook get`, `webhook update`, `webhook delete`, `webhook test` | `GET /webhooks`, `POST /webhooks`, `GET /webhooks/{webhook_id}`, `PATCH /webhooks/{webhook_id}`, `DELETE /webhooks/{webhook_id}`, `POST /webhooks/{webhook_id}/test` | – |
| **Workflows** | Set up; Run and pause; Ideas and approval | `list_workflows`, `create_workflow`, `get_workflow`, `update_workflow`, `pause_workflow`, `resume_workflow`, `run_workflow`, `list_workflow_runs`, `add_workflow_input`, `change_workflow_next_video`, `decide_workflow_plan`, `set_workflow_auto_approve`, `list_workflow_drafts`, `act_on_workflow_draft`, `list_upcoming_videos`, `approve_workflow_drafts`, `plan_videos` | `workflow list`, `workflow create`, `workflow get`, `workflow update`, `workflow delete`, `workflow pause`, `workflow resume`, `workflow run`, `workflow runs`, `workflow input`, `workflow next`, `workflow approve`, `workflow auto-approve`, `workflow drafts`, `workflow draft`, `workflow upcoming`, `workflow approve-all`, `workflow plan` | `GET /workflows`, `POST /workflows`, `GET /workflows/{workflow_id}`, `PATCH /workflows/{workflow_id}`, `DELETE /workflows/{workflow_id}`, `POST /workflows/{workflow_id}/pause`, `POST /workflows/{workflow_id}/resume`, `POST /workflows/{workflow_id}/run`, `GET /workflows/{workflow_id}/runs`, `POST /workflows/{workflow_id}/input`, `POST /workflows/{workflow_id}/next`, `POST /workflows/{workflow_id}/approval`, `POST /workflows/{workflow_id}/auto-approve`, `GET /workflows/{workflow_id}/drafts`, `POST /workflows/{workflow_id}/drafts/{draft_id}`, `GET /workflows/drafts`, `POST /workflows/drafts`, `POST /workflows/plan` | zebracat-workflows |
<!-- capabilities-table:end -->

Old names keep working for a while and the skills never call them: MCP `list_projects` (now `list_videos`), `get_project` (now `get_video`), `list_media` (now `list_uploads`), `get_video_status`, `list_latest_videos`, `generate_script`, `list_prompt_styles`; CLI `presets list`, `models list`, `video status`, `video languages`. API keys and top-ups live at [studio.zebracat.ai/developers](https://studio.zebracat.ai/developers). The first-generation calls (MCP `create_video_from_idea`, `create_video_from_script`, `create_video_from_blog`, `create_video_from_audio`, `create_agentic_video`; REST `/video/idea`, `/video/script`, `/video/blog`, `/video/audio`, `/video/agentic`, `/script_generator`, `/generate_image`) still answer and sit under **Legacy** in the docs; new work uses **Videos**.

**Which call?** It depends on what you have: an idea, a script, a link, a video to copy, a finished video to translate or re-cast, pictures, or a person to reuse. The table in [zebracat-video](zebracat-video/SKILL.md#choose-by-what-the-user-has) picks the call on every surface.

## How It Works

```
Idea / script / URL / audio        Reusable state              Finished video
        ↓                              ↓                            ↓
  zebracat-avatar  →  AVATAR-NAME.md (face + voice)  →  zebracat-video  →  zebracat-translate
  zebracat-voice   →  voice_id                          (script + render)    (localize)
```

Skills share plain-text state at the workspace root: `AVATAR-<NAME>.md` (written by zebracat-avatar, read by zebracat-video) and an append-only `zebracat-video-log.jsonl` (one line per finished video).

## Sign in

Sign in with your Zebracat account (MCP, or the CLI's `zebracat login`: spends your plan's credits), or use an API key (spends API dollars). The skills never ask for a password or a key in the chat. They pick the way in from what is there; the full order is in [CLAUDE.md](./CLAUDE.md).

| Priority | Mode | Trigger | Billing | Best for |
|----------|------|---------|---------|----------|
| 1 | **CLI / REST (API key)** | `ZEBRACAT_API_KEY` is set | Pay-as-you-go | Agents, CI, scripts |
| 2 | **MCP (OAuth)** | MCP tools visible AND no API key | Your Zebracat plan credits | Users on a Zebracat plan |
| 3 | **CLI (signed in)** | No API key, no MCP, `zebracat login` done | Your Zebracat plan credits | Terminal users on a Zebracat plan |

**The rule:** if `ZEBRACAT_API_KEY` is set, the skills use the CLI (or REST) with it. Otherwise they use MCP via OAuth, then the CLI signed in with your account; both bill your plan credits.

- **MCP (zero-setup if on a plan):** connect `https://mcp.zebracat.ai/mcp` to your agent. First call triggers OAuth in your browser.
- **API key (pay-as-you-go):** make a key at [studio.zebracat.ai/developers](https://studio.zebracat.ai/developers), then `export ZEBRACAT_API_KEY=sk-…`.
- **CLI (`zebracat`):** `curl -fsSL https://cli.zebracat.ai | bash`, then `zebracat login` (your Zebracat account, in the browser) or `export ZEBRACAT_API_KEY=sk-…`. Verify with `zebracat auth status`.

## Things to Try

| Prompt | What happens |
|--------|--------------|
| "Make a 30-second cinematic AI video about our launch. Ask me what you need." | Producer flow: intent → style → voice → render → link. |
| "Turn this blog post into a 60-second explainer: [URL]" | Fetches the article, scripts it, generates the video. |
| "Set up Maya from my photo, then make a 30s intro where she speaks." | zebracat-avatar → `AVATAR-NAME.md` → zebracat-video casts her in an AI video. |
| "Make a subway-surfers brainrot short about this fact." | zebracat-brainrot: vertical, fast captions, gameplay background. |
| "Clone my voice from this recording and use it in a video." | zebracat-voice → `voice_id` → zebracat-video. |
| "Translate this video into Spanish, German, and Japanese." | zebracat-translate: one dubbed + captioned video per language. |
| "Find what's trending in skincare and make one like the best." | zebracat-video: Inspiration search → plan → video. |
| "Post it to TikTok tomorrow at 9am." | zebracat-video: shows the exact post, schedules it on your yes. |
| "Make a video every weekday about our blog's new posts; I approve each one." | zebracat-workflows: the schedule, the drafts, your OK before anything posts. |
| "Add captions to this clip and make it vertical." | zebracat-repurpose: the price first, then the new video. |

## Requirements

- A Zebracat account — sign in via MCP (OAuth) or the CLI (`zebracat login`), or use an API key for the CLI / REST path.
- An AI agent that supports skills (Claude Code, Claude.ai, Cursor, Codex, Gemini CLI, OpenClaw, or similar).
- No runtime dependencies. No packages. No build step.

## Security

To report a vulnerability, see [SECURITY.md](SECURITY.md).

One optional shell script:

- **`scripts/update-check.sh`** — compares your local `VERSION` against the latest on GitHub. Read-only, opt-in, transmits nothing.

The other files in `scripts/` are for maintainers (the name and shape checks, the README table, the release zips); the skills never run them.

Data only leaves your machine through MCP / the `zebracat` CLI / the REST API (video generation) and optionally `raw.githubusercontent.com` (the version check).

## Links

- [Zebracat](https://zebracat.ai)
- [Repository](https://github.com/zebracatai/skills)
- [Browse all skills](https://mcp.zebracat.ai/skills)
- [Installation guide](INSTALL.md) · [For agents](INSTALL_FOR_AGENTS.md)
- [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## License

MIT
