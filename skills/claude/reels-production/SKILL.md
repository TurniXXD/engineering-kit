---
name: reels-production
description: Produces short vertical videos (reels, shorts, stories) for the studio or Ostravská Bastlírna from the user's footage, with script, captions, branding and a verified rendered file. Use when asked to make, cut, subtitle or brand a reel or short video.
---

# Reels production

## Tools actually available (checked 2026-12-07; re-check with `command -v`)
- `ffmpeg` / `ffprobe` 8.1.2 (Homebrew). This build has **no** `subtitles`, `ass` or `drawtext` filters: burn text as PNG overlays (`overlay` filter), not with `drawtext`.
- Headless Chromium from Playwright (`~/Library/Caches/ms-playwright/chromium_headless_shell-*`) to render caption and title cards from HTML at exact sizes (see `/meetup-poster` for the command pattern).
- `sips` for image checks, `yt-dlp`, `uv` (for one-off Python tools).
- MCP: Canva (designs, `create-video`), Figma, Zemiro brand templates, DaVinci Resolve bridge (`resolve-ai-bridge`, connects only when Resolve runs).
- Not installed: Whisper or any speech-to-text, ImageMagick, Remotion, TTS. Installing them or using a paid transcription/TTS API needs approval; otherwise ask the user for a transcript or write captions from the script.
- Agent `video-editor` (FFmpeg) can take a well-specified cut list.

## Workflow
1. **Objective and audience**: what the reel should achieve, for whom, which brand (studio or Bastlírna), platform, target length. Default format 1080×1920, 9:16, 30 fps, H.264 + AAC.
2. **Brand context**: read `~/.claude/context/<brand>/` (tone-of-voice, brand). Captions follow the global tone rules (no exclamation marks).
3. **Inspect assets**: `ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of json <file>` for every input. Never modify originals; work in a new output folder (default `~/Downloads/reel-<slug>/`).
4. **Script and storyboard**: hook in the first 2 seconds, beats with timestamps, on-screen text, captions. Get approval before rendering when the script is new.
5. **Footage selection and rough cut**: trim and concatenate with ffmpeg (re-encode to a common format first), scale and crop to 9:16.
6. **Captions and branding**: render caption cards and logo or title overlays as transparent PNGs via headless Chromium, overlay with `enable='between(t,a,b)'`.
7. **Render** the final file.
8. **Verify** with ffprobe: duration, 1080×1920, fps, audio stream present and audible (`volumedetect`), captions in place (extract frames at caption times with `-ss T -frames:v 1` and look at them with Read).
9. **Deliver** the actual file path (and SendUserFile). Never claim a file or feature that was not produced and checked.

Never publish or upload anywhere without explicit approval.
