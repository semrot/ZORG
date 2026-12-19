# MEGA ZORG

A $0-first, local-first production pipeline for original YouTube Shorts.

**Current status:** starter implementation. It can turn an approved idea into a short script, assemble a vertical video from your own/licensed clips and voiceover using FFmpeg, and optionally upload through the official YouTube Data API after you configure OAuth.

## What this is (and isn't)

- The "swarm" is a set of small, explicit workflow roles: Planner, Hook Writer, Script Editor, Producer, and Publisher.
- In this free starter, those roles use deterministic templates and local files. There are no paid model/API calls and no hidden cloud workers.
- It does not promise views, subscribers, or revenue. Growth depends on originality, audience response, consistency, and platform rules.
- It does not scrape other creators' videos or reuse copyrighted material.
- Uploading is opt-in and requires your own Google OAuth consent. Nothing is published by default.

## Quick start (Windows)

1. Install Python 3.11+ and FFmpeg. Make sure `python` and `ffmpeg` work in Command Prompt.
2. Download this repository (Code → Download ZIP), extract it, and open a terminal in the extracted folder.
3. Run:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python zorg.py plan
python zorg.py draft --idea-id zorg-001
```

4. Put your own or properly licensed vertical footage in `assets/video/`. Add a voiceover as `assets/audio/voiceover.mp3` (or use a silent video for the first test).
5. Update `config.json` with the asset paths and run:

```powershell
python zorg.py render --idea-id zorg-001
```

Output is written to `output/`. Review it before publishing.

## Commands

- `python zorg.py plan` — show the idea backlog and workflow roles.
- `python zorg.py draft --idea-id zorg-001` — create an editable script in `output/scripts/`.
- `python zorg.py render --idea-id zorg-001` — assemble a 9:16 MP4 with FFmpeg.
- `python zorg.py check` — check local prerequisites and configuration.
- `python zorg.py upload --video output/zorg-001.mp4` — optional upload; requires YouTube OAuth setup and `upload_enabled: true`.

## $0 operating mode

Python and FFmpeg are free. Use your own footage, self-recorded narration, or assets whose license explicitly allows your intended use. Free software does not mean every online asset is free to reuse. No hosting service is required for the local workflow.

## YouTube upload setup (optional)

1. Create a Google Cloud project in your own account.
2. Enable **YouTube Data API v3**.
3. Configure an OAuth consent screen and create an OAuth client ID for a Desktop app.
4. Download the OAuth client JSON into this folder as `client_secret.json` (never commit it).
5. Install optional dependencies: `python -m pip install -e ".[youtube]"`.
6. Set `upload_enabled` to `true` in `config.json` only after reviewing the code and your channel settings.
7. Run the upload command and complete Google's consent screen yourself.

YouTube API projects may have quota limits and API uploads may be subject to platform verification/audit restrictions. The first upload should be private or unlisted for testing. The program defaults to private visibility.

## Workflow

1. Planner selects an idea from `content/ideas.json`.
2. Hook Writer drafts a strong opening line.
3. Script Editor creates a concise, original 20–40 second script.
4. Producer combines approved footage, narration, and captions.
5. Human review checks factual accuracy, rights, quality, and title.
6. Publisher uploads only when explicitly enabled and authenticated.

## Safety and quality rules

- Do not present invented claims, fake emergencies, or misleading thumbnails/titles as facts.
- Fact-check factual scripts and add sources to the script notes.
- Use only footage, music, and voice recordings you own or are licensed to use.
- Avoid repetitive, mass-produced uploads. Add original commentary and meaningful editing.
- Keep OAuth secrets, tokens, and personal data out of Git.

## Project layout

```
zorg.py                 CLI and workflow orchestration
config.json             Local settings
content/ideas.json      Editable idea backlog
assets/video/           Your licensed footage
assets/audio/           Your narration and licensed audio
output/                 Draft scripts and rendered videos
tests/                  Basic tests
```

## Roadmap

- [x] Local idea backlog and role-based workflow
- [x] Script drafting with hook-first structure
- [x] FFmpeg vertical video assembly
- [x] Optional official YouTube API upload
- [ ] Pluggable local model support (optional; must remain $0)
- [ ] Analytics import and retention-based experiment tracking
- [ ] Queue, approval dashboard, and scheduled publishing

Contributions and issues are welcome. Keep the default workflow review-first.
