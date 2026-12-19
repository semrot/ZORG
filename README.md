# MEGA ZORG

A free-first, local-first workflow for creating original YouTube Shorts.

## What exists now

- A small role-based workflow: Planner, Hook Writer, Script Editor, Producer, Quality Gate, Publisher.
- An editable idea backlog in `content/ideas.json`.
- Script drafting and local video assembly using Python and FFmpeg.
- Optional official YouTube upload, disabled by default and requiring your own Google OAuth consent.
- A basic test suite and GitHub Actions CI.
- An optional local AI swarm using Ollama (Planner, Hook Writer, Script Writer, Quality Editor); disabled by default and no paid API required.

The starter does **not** call paid AI APIs, run cloud agents, or guarantee views or revenue. "Swarm" currently means separate workflow roles implemented locally. A local model adapter can be added later without adding API fees.

## Run on Windows

Install Python 3.11+ and FFmpeg, then open PowerShell in the downloaded repository:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python zorg.py plan
python zorg.py draft --idea-id zorg-001
python -m pytest
```

For the optional local AI swarm, install and run Ollama, download a model in Ollama, set local_ai.enabled to true in config.json, then run python zorg.py ai-draft --idea-id zorg-001. This runs locally; model downloads require disk space and local compute.

To render a test video, place footage you own or are licensed to use at `assets/video/background.mp4` and narration at `assets/audio/voiceover.mp3`, then run:

```powershell
python zorg.py check
python zorg.py render --idea-id zorg-001
```

Rendered videos go in `output/`. Inspect every video before publishing.

## Optional YouTube upload

Upload is disabled in `config.json`. To opt in, create your own Google Cloud project, enable YouTube Data API v3, configure OAuth for a Desktop app, and put the OAuth client file at `client_secret.json`. Install the optional dependencies with `python -m pip install -e ".[youtube]"`. Review the code, then deliberately set `youtube.upload_enabled` to `true`. The first upload is private. Never commit OAuth files, tokens, or API keys.

## Copyright, quality, and safety

- Use original scripts and footage you own or are licensed to use.
- Do not bulk-copy other GitHub projects or scrape/repost other creators' videos.
- Check third-party licenses, maintenance, and security before adding dependencies.
- Fact-check claims and keep source notes with scripts.
- Avoid repetitive mass-produced uploads; add meaningful original commentary and editing.
- Keep secrets and private assets out of Git.

## Project map

- `zorg.py` — CLI and workflow roles
- `config.json` — local settings
- `content/ideas.json` — idea backlog
- `assets/` — local media folders
- `output/` — generated drafts and videos
- `tests/` — basic automated tests
- `docs/INTEGRATIONS.md` — integration and third-party code policy

## Current roadmap

- [x] Local workflow roles and idea backlog
- [x] Hook-first script drafting
- [x] FFmpeg 9:16 video assembly
- [x] Optional private-by-default YouTube upload
- [x] GitHub Actions test workflow
- [ ] Local AI model adapter (optional, no paid API)
- [ ] Captions, title/thumbnail helper, and quality checks
- [ ] Analytics import and retention experiment tracking
- [ ] Review queue and scheduling

No system can promise 1 million views or income. MEGA ZORG should optimize based on actual audience retention and feedback.
