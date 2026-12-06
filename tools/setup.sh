#!/usr/bin/env bash
# One-time environment setup (idempotent). Run at the start of every cloud session.
set -e
pip install -q --break-system-packages playwright numpy scipy edge-tts 2>/dev/null || pip install -q playwright numpy scipy edge-tts
python3 -m playwright install chromium >/dev/null 2>&1 || true
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
command -v espeak-ng >/dev/null || (apt-get install -y -qq espeak-ng >/dev/null 2>&1 || true)
echo "setup ok"
