# REELIX

**Every Moment. A Reel Worth Sharing.**

REELIX transforms long-form videos into engaging short-form clips. Create, edit and repurpose content effortlessly with an intelligent video clipping platform.

Paste a YouTube, Twitch, Kick, or local video link. REELIX detects peak moments and cuts them into vertical **9:16** clips with a **hook up front** and **word-by-word captions** (English, Hindi, and Hinglish), plus generated titles, post captions, and hashtags.

Free and local: runs directly on your machine with no subscription and no upload limits.

> **CLI compatibility note:** For backward compatibility with existing scripts and workflows, the Python package and CLI command remain `clipcutter` (`uv run clipcutter ...`).

### Easiest: download the desktop app

**[Download REELIX for Mac or Windows](https://github.com/pandeymynk/clipcutter/releases/latest)**, install,
and launch. Nothing else to configure. First-open security warnings and setup notes:
**[docs/INSTALL.md](docs/INSTALL.md)**.

### From source (developers)

```bash
git clone https://github.com/pandeymynk/clipcutter.git && cd clipcutter
bash scripts/setup.sh            # Windows: powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
uv run clipcutter serve          # open http://localhost:8787
```

Full setup guide for macOS, Windows, and Linux: **[docs/SETUP.md](docs/SETUP.md)** · 📄 [PDF version](docs/ClipCutter-Setup-Guide.pdf)

---

## What each reel looks like

| Part | What happens |
|---|---|
| **Hook** (first ~2.5 s) | The peak moment, zoomed in, with bold hook text and a bass hit |
| **Main** | Rewinds to the setup, then plays build-up → payoff |
| **Captions** | 1–3 words at a time, spoken word highlighted, reaction emoji, English + Hindi (Devanagari) + Hinglish |
| **Layout** | Automatic: facecam split layout when a webcam is detected, otherwise centered video over a blurred background |
| **Output** | 1080×1920 MP4, loudness normalized (`-14 LUFS`) for TikTok / Shorts / Reels, plus a `.json` with title, caption, and hashtags |

## Features

- **Any source link:** YouTube, Twitch, Kick, and ~1000 sites via `yt-dlp`, or local video files
- **Fast pipeline:** Downloads once and uses platform captions when available (no speech-to-text wait)
- **Multi-signal moment detection:** Loudness spikes, chat bursts, scene cuts, and English/Hindi hype cues
- **Virality score** (0–99) on every clip
- **Creator tracker:** Add channels and clip new uploads automatically (`discover` finds popular channels by topic)
- **Local Studio web app:** Paste a link, monitor live progress, preview, and edit hook/captions/layout in the browser
- **Caption styles:** `genz` (default), `hype`, or `clean`, with Hinglish hooks for Hindi streams
- **Optional AI hooks:** Claude, Ollama, or free OpenAI-compatible keys (NVIDIA, Groq, OpenRouter, Gemini)
- **Agent-ready:** Configured for AI coding agents ([AGENTS.md](AGENTS.md))

## Website (multi-user, deployable)

A full web platform with accounts, monthly plans, text-first moment preview, built-in editor (hook text, captions, trim, layout), and PWA support. Even 24-hour streams analyze in seconds by reading captions, chat, and replay graphs first, downloading only the clip segment.

```bash
uv run clipcutter site            # http://localhost:8000
uv run clipcutter site-worker     # background worker
```
Deploy guide: [docs/DEPLOY.md](docs/DEPLOY.md) · Architecture: [docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)

## Live mode: clip while the stream is live

```bash
uv run clipcutter live https://www.twitch.tv/<channel>          # or YouTube live / kick.com/<channel>
```
Records live streams in 5-minute chunks without re-encoding while capturing live chat, scoring each segment, and rendering strong moments minutes behind the live feed.

## Command line

```bash
uv run clipcutter run "https://www.youtube.com/watch?v=..." --clips 3
uv run clipcutter discover "gta 6 live"
uv run clipcutter add https://www.youtube.com/@channel --keyword gta
uv run clipcutter track --every 30
uv run clipcutter doctor          # verify local tools & dependencies
```

Custom settings: copy `config.example.yaml` to `config.yaml`.

## How it works

1. **Ingest:** Downloads the video and captions/chat replay with `yt-dlp`.
2. **Transcript:** Uses platform captions when present, or local Whisper (`faster-whisper` / `mlx-whisper`).
3. **Score:** Combines audio, chat, speech, and visual signals per second, then snaps clips to sentence boundaries.
4. **Write:** Generates hooks, titles, captions, and hashtags (built-in templates or configured LLM).
5. **Render:** Composites hook + main segment + layout + Pillow caption overlays + loudness normalization via `ffmpeg`.

Roadmap and comparison: [PLAN.md](PLAN.md).

## Responsible use

Only publish clips of content you own or have permission to clip (such as a streamer's official clipper program). Tracked creators include a `permission` flag for this purpose.
