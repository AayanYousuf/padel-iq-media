# Padel IQ autopilot

Spec driven video factory plus daily instructions for a Claude Code scheduled task.
Run locally: `bash tools/setup.sh && python tools/build.py specs/middle-ball-quiz.json out/quiz.mp4`
Daily run: see `CLAUDE.md`. Formats and schema: see `FORMATS.md`.
Voiceover uses the free Microsoft Edge neural voice through the `edge-tts` package and needs internet access to speech.platform.bing.com.
