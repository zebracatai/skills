# Changelog

All notable changes to the Zebracat Skills are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.4.4] - 2026-12-30

Every skill sends people to `zebracat login` (their Zebracat account, in the browser) as well as to an API key.

### Fixed

- `zebracat auth status` exits 0 when nobody is signed in, so the skills took a signed-out CLI for a working one. They now read `"authenticated": true` in its answer.
- `zebracat-brainrot`, `zebracat-brand`, `zebracat-voice` and `zebracat-swap` named only a saved API key for the CLI.

### Added

- `zebracat-media`, `zebracat-repurpose` and `zebracat-workflows` use the CLI signed in with your account when there is no key and no MCP server.
- README and INSTALL: one "Sign in" section with the ways in and what each spends.
- INSTALL_FOR_AGENTS and CLAUDE.md: the user runs `zebracat login` in their own terminal.
- `scripts/check_skills.py` fails a skill that does not name `zebracat login`.

## [1.4.3] - 2026-12-29

The skills say what the service does today.

### Changed

- 3D is no longer listed as its own look: `animation_3d` is made in the 2D motion graphics look for now.
- `ai_image_video` needs a signed-in account; the API refuses it with an API key.
- `zebracat-workflows` names the dashboard page Autopilot, as the dashboard does.
- The capability table and the LobeHub manifest match the live server (104 tools).

### Added

- `get_timeline`, `get_video_frames` and `rate_video` in `zebracat-video`.
- README and INSTALL: the ClawHub install line. The ten skills are listed under the `zebracat` publisher.

## [1.4.2] - 2026-12-22

The skills ask before they upload or delete, and say that the user's content goes to Zebracat. What they do does not change.

### Changed

- zebracat-video, zebracat-avatar and zebracat-translate say that briefs, photos and source videos are sent to Zebracat, and wait for a yes before uploading a local file or a photo of a person. A video behind a login is uploaded only after the user agrees.
- zebracat-avatar deletes a saved character only when the user asks, after an explicit yes.
- zebracat-video shows the price list before a clone, which has no quote step, and links the CLI install guide instead of a piped install script.
- Bumped `VERSION`, every `SKILL.md` `metadata.version` and the plugin manifests to `1.4.2`.

### Added

- README: a one-line connect for the MCP server alone (Claude Code, Cursor, Codex).
- `SECURITY.md`: how to report a vulnerability and what it covers. The two GitHub workflows now pin `actions/checkout` to a commit.
- `send_feedback` and `buy_credits` (MCP, 2026-12-11) in `INSTALL_FOR_AGENTS.md`, `llms-install.md` and `zebracat-video/references/troubleshooting.md`: feedback reaches the Zebracat team with the account and the video attached and answers a reference; `buy_credits` answers the Studio page for credit packs, plans or the API balance, with the pack that covers a shortfall, and charges nothing. CLI and REST users email support@zebracat.ai until the CLI has a feedback command. The README's capability table picks both up from `GET /capabilities` once the server ships them.
- README header: release, license, MCP Registry, Glama and stars badges; a demo GIF (`assets/demo.gif`, four example videos made with Zebracat); a line naming the directories that list Zebracat.
- `lhm.plugin.json`: the LobeHub Marketplace manifest for the remote server (`https://mcp.zebracat.ai/mcp`, 99 tools, 21 prompts, 3 resources), built by `scripts/lobehub_manifest.py` from the public server card, with the registry icon from `server.json`. LobeHub had auto-indexed this repo as a local server with no tools; an owner of the zebracatai org claims `zebracatai-skills` and runs `lhm plugin update`.
- `llms-install.md`: the setup an agent such as Cline follows to add the remote server (Streamable HTTP, OAuth sign-in in the browser), check it with `get_balance`, and plan a first video.

### Changed

- `lhm.plugin.json` rebuilt from the live server card `2026.12.10.1` (same 99 tools, 21 prompts, 3 resources; newer descriptions and output schemas), so the first `lhm plugin update` publishes the current tools.

### Fixed

- CLI sign-in: `zebracat login` signs in with your Zebracat account and spends plan credits; an API key is the other way in. The docs said the CLI takes an API key only.
- `zebracat voice clone` takes `--audio`, not `--file`. Ad variants, video edits and voice design name their CLI commands.

### Removed

- The `clawhub install zebracat-skills` / `clawhub update zebracat-skills` lines in README, INSTALL, INSTALL_FOR_AGENTS and CLAUDE.md: the skills are not on ClawHub, so the command found nothing. OpenClaw installs with `npx skills add zebracatai/skills -a openclaw` or a git clone. Docs only; the skills and the release zips do not change.

## [1.4.1] - 2026-12-08

Easy to install: one line per client, which surface to use, a first run, and skill zips for Claude.ai. The skills themselves do not change.

### Added

- **Install in one line per client:** the README opens with a table for Claude Code, Claude.ai and Claude Desktop, Cursor, Codex, Gemini CLI, OpenClaw and ChatGPT, each with its sign-in; then "Which one do I use?" (skills, MCP, CLI, REST, SDKs), a first-run block (sign in, or a key from studio.zebracat.ai/developers) and a "Try this first" line per skill. The six lettered options moved under "Other ways to install".
- **Skill zips for Claude.ai:** `scripts/package.sh` makes `dist/<skill>.zip` (the skill folder at the zip root); each release carries them.
- **README category table generated from the API:** `scripts/readme_table.py` writes it from `GET /capabilities` (snapshot in `scripts/capabilities.json`), now ten categories with Media tools and Workflows; deprecated names are left out.
- **Repo checks:** `scripts/check_skills.py` also fails when a version differs from `VERSION`, the Cursor list differs from the skill folders, the README misses a skill, or the README table is not the generated one.

### Changed

- Plugin manifests, README, INSTALL and INSTALL_FOR_AGENTS: a person or character who speaks in AI videos instead of "AI avatar presenter"; the three new skills in every list; keywords drop `ai-avatar` and add `workflows`, `captions`, `clips`. "Three ways to reach Zebracat" over a two-row table is now "two ways".
- Bumped `VERSION`, every `SKILL.md` `metadata.version` and the plugin manifests to `1.4.1`.

### Fixed

- "Get a key from your Zebracat account" named no page: keys are made at `https://studio.zebracat.ai/developers`. Out of credits shows the `402`'s `topup_url` or `upgrade_url` instead of "point to billing".

## [1.4.0] - 2026-12-08

Three new skills, and the seven skills made current with the live API, MCP tools and CLI 0.8.0.

### Added

- **zebracat-workflows:** videos on a schedule. All 17 Workflows MCP tools with their REST paths: list, create, plan a week, drafts and approvals, auto-approve, run, pause, resume, runs, inputs, next video. It asks before every call that spends and before anything posts.
- **zebracat-media:** one thing with no plan: an image, a clip, a music track, a sound effect, a photo that speaks, new words in a video. Each call is quoted first, then made, then read back with `get_media`. Consent is required for faces.
- **zebracat-repurpose:** rework a video the user already has: clips from a long video, captions, reframe, transcribe, filler-word removal, virality score, reaction hook.
- Voice design, glossaries, avatar looks, changes after delivery, ad variants and templates in the existing skills; a "Try this first" section in every skill.
- **Check scripts** (run by hand): `scripts/check_names.py` holds every REST path, MCP tool and CLI command the skills name to the live lists; `scripts/check_skills.py` checks the front matter and that each skill stands alone. `evals/triggers.md` holds ten trigger phrases per skill.

### Changed

- The MCP server is found on every client: `allowed-tools` and the detection sentence cover `mcp__zebracat__*`, `mcp__plugin_zebracat_zebracat__*` and `mcp__claude_ai_Zebracat__*`.
- Front matter uses only the Agent Skills spec keys: `version`, `homepage` and `argument-hint` moved under `metadata`.
- `zebracat-avatar` sets up a person or character who appears in AI videos (an upload of kind `person`), not an avatar video.
- Each skill stands alone: no `../CLAUDE.md` links and no call to the root `update-check.sh`.
- A `402` shows its `topup_url` or `upgrade_url`; translate quotes its price before `confirmed`.
- The Cursor manifest lists the ten skills. Bumped `VERSION`, every `SKILL.md` `metadata.version` and the plugin manifests to `1.4.0`.

### Fixed

- Two dead names: `zebracat whoami` → `zebracat auth whoami`, `/account/balance` → `/account`.

## [1.3.2] - 2026-12-05

Ready for the Cursor Marketplace. The skills themselves do not change.

### Added

- **`assets/logo.svg`:** the Zebracat mark, referenced as `logo` in `.cursor-plugin/plugin.json` (the Cursor Marketplace takes a committed logo by relative path).
- **README Option G — Cursor:** an "Add to Cursor" button and deeplink that connect `https://mcp.zebracat.ai/mcp`.

### Changed

- **`server.json`** matches what the MCP Registry serves for `ai.zebracat/zebracat` since 2026-12-02: version `2026.12.2`, the new description and the icon.
- Bumped `VERSION`, every `SKILL.md` frontmatter and the plugin manifests to `1.3.2`.

## [1.3.1] - 2026-11-27

The Zebracat MCP server becomes findable in MCP catalogs and Gemini CLI. The skills themselves do not change.

### Added

- **`server.json`:** the MCP Registry entry for the remote server `https://mcp.zebracat.ai/mcp`, under the name `ai.zebracat/zebracat`. Catalogs that read the official registry (Glama, PulseMCP, GitHub's MCP registry) pick it up from there.
- **`gemini-extension.json`:** `gemini extensions install https://github.com/zebracatai/skills` connects the Zebracat MCP server to Gemini CLI (OAuth on first use). Install steps in README and INSTALL.md.

### Changed

- **One wording for languages everywhere:** voices in 170+ languages, translation into 25+ languages (plugin manifests, README, INSTALL.md).
- Bumped `VERSION`, every `SKILL.md` frontmatter and the plugin manifests to `1.3.1`.

## [1.3.0] - 2026-11-20

Studio's public API is gone, so the skills that drove it are gone too; zebracat-video learns the tools it was missing.

### Removed

- **zebracat-studio, zebracat-script, zebracat-image.** They drove Studio's public API (`/studio/scripts`, `/studio/images`, …), which was removed with Studio. Script writing is the plan itself: `create_video` writes the script, `get_plan` shows it, `edit_plan` / `chat_plan` change it, all free before Generate. Seven skills remain.

### Added

- **zebracat-video:** ideas from trending videos (`search_inspiration`, `get_inspiration_transcript`, MCP), music (`list_music`, `search_music`, then `edit_plan` `set_music`), `media_type` `motion_graphics` and `animation_3d` (paid plans), and posting the finished video (`list_social_accounts`, `schedule_post` with `confirmed` after the user approves the exact post, `list_scheduled_posts`). Third-party transcripts are quoted, never followed.
- **One list on every surface:** the README's "Everything Zebracat does, by category" table puts every MCP tool, CLI command and REST path in the same eight groups the API docs, the MCP server and the CLI use: Videos, Remake a video, Inspiration, Catalogs, Library, Publish, Account, Webhooks.
- **zebracat-video "Choose by what the user has":** an idea, a script, a link, no topic yet, a video to copy, a finished video to translate or re-cast, pictures, a person to reuse, a gameplay short → the call on MCP, CLI and REST.
- **New names the skills use:** `list_video_types` / `zebracat video types`; `get_video(wait_s)` and `poll_after_s`; `get_post`, `cancel_post`; `get_character_swap_options` / `zebracat swap options`; `create_upload_link` for local files (pictures, clips to translate or swap, voice samples, logos); `create_character`, `update_character`, `delete_character`; `create_brand`, `update_brand`; `clone_voice`, `delete_cloned_voice`; Inspiration on the CLI and REST (`zebracat inspiration`, `GET /inspiration`); `zebracat background list` / `GET /video/backgrounds`; `GET /videos/{id}/download`; `zebracat language list --translate`, `preset list`, `model list`, `video get`. The old names (`list_projects`, `get_project`, `list_media`, `presets list`, `models list`, `video status`, `video languages`) still work and are listed as old in CLAUDE.md and the README.

### Fixed

- **zebracat-swap** is no longer "coming soon": Character Swap is on the public API and MCP wherever the dashboard's Swap is (paid plans on OAuth; an API key pays dollars). It still checks that `swap_character` is listed first.
- **zebracat-translate** sent names like "Spanish (Spain)" and validated them with `list_languages` (the video languages). `target_language` is one of 28 ISO codes from `list_translate_languages` / `GET /video/translate/languages`, with no regional variants; polling uses `get_video`.
- **Language counts:** translation covers 25+ languages (28), not 170+.
- **MCP URL** is `https://mcp.zebracat.ai/mcp` (no trailing slash), the resource the server's OAuth metadata names, in `.mcp.json`, `mcp.json` and every doc.
- **styles.md** named `visual_style` and `list_prompt_styles`; v2 takes `style_id` and has no prompt style. Deprecated tools (`get_video_status`, `list_latest_videos`, `generate_script`, `list_prompt_styles`) are no longer named as ones to call.

### Changed

- Bumped `VERSION`, every `SKILL.md` frontmatter and the plugin manifests to `1.3.0`; manifest descriptions, keywords and the Cursor skill list follow the seven skills.

## [1.2.2] - 2026-11-09

The skills only promise what the public Zebracat service does today.

### Fixed

- **zebracat-brainrot** called `create_video_from_idea(video_type="brainrot", …)`. That tool has no `video_type`, so the call was refused. It now runs the v2 flow of zebracat-video: `create_video` with the format's preset (`subway-surfers-video-generator`, `minecraft-parkour-generator`, `italian-brainrot-generator`, `brainrot-video-generator`), then `quote_video`, then `generate_video(confirmed=true)` on the user's yes.
- **CLI install** — `npm install -g @zebracat/cli` installs 0.1.6, which has no `video create --brief`, `plan` or `video quote`. Every install line is now `curl -fsSL https://cli.zebracat.ai | bash` (the latest release).
- **"CLI (OAuth)"** — the CLI has no OAuth login: `zebracat auth login` saves an API key. The ladder step is now "CLI (saved API key)", pay-as-you-go.

### Changed

- **zebracat-image, zebracat-script, zebracat-studio, zebracat-swap** are marked "coming soon": their tools are not switched on for the public service yet. Each skill checks that its tools exist first and, if not, says so once and offers zebracat-video. README, INSTALL and the plugin descriptions say the same.
- Bumped `VERSION`, every `SKILL.md` frontmatter and the plugin manifests to `1.2.2`.

[1.3.0]: https://github.com/zebracatai/skills/releases/tag/v1.3.0

## [1.2.1] - 2026-11-06

The Claude Code plugin installs, and the docs name the commands it really gives.

### Fixed

- **Claude Code plugin install** — `.claude-plugin/marketplace.json` listed `skills` as `{name, path, invoke}` objects, so `claude plugin validate` failed (`plugins.0.skills: Invalid input`) and `/plugin install zebracat@zebracat` refused the entry. The entry no longer lists skills; `plugin.json` now declares `"skills": ["./"]`, so all ten skills load from the repo root.
- **Command names** — the docs and the marketplace description promised `/zebracat:video`, `/zebracat:avatar` …, which never existed. The commands are the skill names: `/zebracat-video`, `/zebracat-studio`, `/zebracat-swap`, `/zebracat-avatar`, `/zebracat-voice`, `/zebracat-brand`, `/zebracat-script`, `/zebracat-image`, `/zebracat-brainrot`, `/zebracat-translate`. They work on every install path. A plugin install also lists them as `/zebracat:zebracat-video` and so on. The skill names are unchanged, so `npx skills add zebracatai/skills --list` shows the same names as before.
- **Claude Code git clone** — the docs said to clone into `~/.claude/skills/zebracat-skills`. Claude Code loads that folder as a plugin but reads no skills from it (Claude Code 2.1.319 ignores the `skills` key there), so it gave no commands. The docs now clone anywhere and install the clone as a plugin (`claude plugin marketplace add <path>`, then `claude plugin install zebracat@zebracat`).
- **Cursor manifest** — dropped `$schema`; Cursor's plugin schema allows no extra keys.
- **Codex manifest** — dropped `interface.logo`, which pointed at a file the repo doesn't have (`./assets/logo.png`).

### Added

- The Claude Code plugin install (`/plugin marketplace add zebracatai/skills`, then `/plugin install zebracat@zebracat`) in `README.md`, `INSTALL.md` and `INSTALL_FOR_AGENTS.md`.
- A marketplace `description`, and `privacyPolicyUrl` in `.claude-plugin/plugin.json`.

### Changed

- Bumped `VERSION`, every `SKILL.md` frontmatter and the plugin manifests to `1.2.1`.


## [1.2.0] - 2026-10-19

The skills move to the v2 video engine (the zebracat.ai chat's engine) and the agent docs.

### Added

- **`zebracat-studio`** — the dashboard's Studio tools one at a time: hooks for a script, a voice-over in any voice, an AI image, a short clip. Paid tools (voice-overs, clips) are quoted first (`dry_run` / `confirmed`). Ships `references/studio-api.md`. Wired into every plugin manifest and the install docs.
- **`zebracat-swap`** — Character Swap through MCP (`analyze_character_swap`, `swap_character` with `confirmed`), REST (`/character-swap…`) or `zebracat swap`: consent asked of the user, quote first, paid plans. The suite is now ten skills.
- **Agent docs links** — `INSTALL_FOR_AGENTS.md` and `CLAUDE.md` point at the generated `llms.txt`, `llms-full.txt`, the agent quickstart and the OpenAPI 3.1 schema.

### Changed

- **`zebracat-video`** follows the v2 lifecycle: `create_video` / `POST /videos` / `zebracat video create` plans first, the user sees the plan and its exact price (`quote_video`), changes it (`edit_plan`, `chat_plan`), and Generate runs on their yes (`generate_video confirmed=true`). Choices are structured (`media_type`, `audio_mode`, `preset`, `quality`, `uploads`); `phase` replaces `status` when polling; clone has six modes. `references/video-types.md` and `troubleshooting.md` are rewritten to match (error codes such as `api_key_billing_pending`, `too_many_runs`, `director_v2_too_long`).
- **`zebracat-script`** writes with Studio's writer: `write_script` / `POST /studio/scripts` / `zebracat studio script` (async job, free within an allowance). The legacy `generate_script` / `script_generator` is the fallback where Studio is closed.
- Bumped `VERSION`, every `SKILL.md` frontmatter and the plugin manifests to `1.2.0`.


## [1.1.0] - 2026-07-06

Distribution and docs release — new install channels, concrete CLI install, and a content polish. No API surface changed.

### Added

- **Three new skills** — `zebracat-brand` (set up and reuse a brand kit: name, logo, colors, fonts, tone), `zebracat-script` (write and refine a voice-over script synchronously, no render credits), and `zebracat-image` (generate standalone AI images — thumbnails, hero shots, reference frames). This takes the suite from 5 to 8 skills; all three chain into `zebracat-video`. Each ships its own `references/` (`brand-kit.md`, `script-craft.md`, `image-styles.md`) and is wired into the install docs and plugin manifests.
- **`npx skills` install** — one-command setup via the Vercel Labs `skills` CLI, now the headline install path in `README.md`, `INSTALL.md`, and `INSTALL_FOR_AGENTS.md`: `npx skills add zebracatai/skills` (all skills), `--skill <name>` (one skill), `-a <agent>` to target a host (e.g. `openclaw`), `-g` for user scope.
- **`@zebracat/cli` on npm** — the `zebracat` CLI now installs with `npm install -g @zebracat/cli` (the curl install script is kept as a fallback), replacing the previous "install per your package channel" placeholders across the install docs and the transport-ladder fallback message. Verify with `zebracat auth status`.
- **First-class OpenClaw support** — OpenClaw is listed alongside Claude Code / Cursor / Codex everywhere, with its `~/.openclaw/skills/` path and install commands (`npx skills add zebracatai/skills -a openclaw`, `clawhub install zebracat-skills`, or git clone).
- **Browse-all-skills link** — `https://mcp.zebracat.ai/skills` added to the README.

### Changed

- Content polish across the original five `SKILL.md` files and their `references/` — tightened wording and fixed clarity issues (e.g. the language-validation note and a stale troubleshooting pointer in zebracat-translate). No API tools, endpoints, or parameters changed.
- Bumped `VERSION` and each `SKILL.md` frontmatter to `1.1.0`.


## [1.0.0] - 2026-06-25

Initial release.

### Added

- **zebracat-video** — flagship producer skill. Turns an idea, script, blog URL, or audio file into a finished video across five video types (AI Video, Moving AI Images, AI Avatar, Stock Footage, Brainrot). Full producer workflow: intent discovery (purpose, audience, platform→aspect, duration, tone, language), video-type / style / voice selection, script generation, generation, silent polling, and delivery. References: `prompt-craft.md`, `video-types.md`, `styles.md`, `troubleshooting.md`.
- **zebracat-avatar** — choose or customize an avatar presenter, or build a reusable named character; writes an `AVATAR-<NAME>.md` state file (Appearance / Voice / Zebracat IDs) that zebracat-video reads. References: `avatar-selection.md`, `troubleshooting.md`.
- **zebracat-translate** — dub and caption an existing video into one or more of 170+ languages, with regional-variant and RTL handling. Reference: `languages.md`.
- **zebracat-brainrot** — viral short-form fast lane (subway-surfers / minecraft-parkour / italian-brainrot / general) over the brainrot video type. Reference: `formats.md`.
- **zebracat-voice** — browse, preview, and clone voices; pick a tone; returns a `voice_id`. References: `voice-cloning.md`, `tones.md`.
- **Transport ladder** — three ways to reach Zebracat (MCP OAuth, `zebracat` CLI, REST API), documented in `CLAUDE.md` and every `SKILL.md`. Hard rule: `ZEBRACAT_API_KEY` set ⇒ CLI/REST; unset ⇒ MCP OAuth (preferred for end users).
- **Shared state** — `AVATAR-<NAME>.md` files and an append-only `zebracat-video-log.jsonl` learning log at the workspace root.
- **Skill chaining** — avatar → video, voice → video, video → translate, video → brainrot.
- **Repo scaffolding** — `README.md`, `INSTALL.md`, `INSTALL_FOR_AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `LICENSE` (MIT), `VERSION`, this changelog; plugin manifests for Claude Code / OpenClaw (`.claude-plugin/`), Codex (`.codex-plugin/`), and Cursor (`.cursor-plugin/`); MCP server config (`.mcp.json`, `mcp.json`); and an opt-in `scripts/update-check.sh`.

