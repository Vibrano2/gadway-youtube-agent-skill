#!/usr/bin/env bash
# Gadway YouTube Agent Skill installer. Idempotent.
# Usage: ./install.sh [skills-dir]   (default: ~/.claude/skills)
# Owner local install example: ./install.sh ~/workspace/custom-skills
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$HOME/.claude/skills}"
mkdir -p "$DEST" "$HOME/.claude/youtube/profiles"
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="$DEST/.gadway-yt-backup-$STAMP"
backed=0
for d in "$SRC"/skills/yt-*; do
  name="$(basename "$d")"
  if [ -e "$DEST/$name" ]; then
    mkdir -p "$BACKUP"; cp -r "$DEST/$name" "$BACKUP/"; backed=1
  fi
  rm -rf "$DEST/$name"
  cp -r "$d" "$DEST/$name"
  rm -rf "$DEST/$name/__pycache__"
done
# Profiles where installed routing resolves: ../gadway-yt-profiles/ from each skill
rm -rf "$DEST/gadway-yt-profiles"
mkdir -p "$DEST/gadway-yt-profiles"
cp "$SRC"/profiles/*.md "$DEST/gadway-yt-profiles/"
cp "$SRC"/profiles/*.md "$HOME/.claude/youtube/profiles/"
cp "$SRC"/templates/claim-ledger.md "$SRC"/templates/posting-qa-checklist.md "$SRC"/templates/data-log.csv "$DEST/gadway-yt-profiles/" 2>/dev/null || true
# Voice profile: create only if missing, never overwrite
if [ ! -e "$HOME/.claude/youtube/voice.md" ]; then
  cp "$SRC/templates/voice.md" "$HOME/.claude/youtube/voice.md"
  echo "voice.md created from template"
else
  echo "voice.md exists, kept untouched"
fi
[ "$backed" = 1 ] && echo "replaced skills backed up to $BACKUP"
echo "installed $(ls -d "$DEST"/yt-* | wc -l) skills to $DEST"
echo "profiles: $DEST/gadway-yt-profiles ($(ls "$DEST/gadway-yt-profiles"/*.md | wc -l) files)"
