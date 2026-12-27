---
name: yt-retention
description: >-
  Read a YouTube Studio audience-retention export and find where viewers
  actually leave, then say what to change. Use for "why do people stop
  watching", "my retention is bad", a pasted retention chart or CSV, or "fix
  my pacing".
---

# yt-retention

## Gadway channel routing (read first)

This is the Gadway Tech edition. Before doing anything else, pick the channel profile and follow it. Profile rules override the generic defaults in this skill.

Profile location: in this repo the profiles live at `../../profiles/` relative to this file. After `install.sh`, they live at `../gadway-yt-profiles/` next to the installed skills. Use whichever path exists.

- Absurdly Real TV: `absurdly-real-tv.md`
- GeoStory: `geostory.md`
- Then They Meet: `then-they-meet.md`
- The Case File: `the-case-file.md`
- The Bible Story TV: `the-bible-story-tv.md`
- Always also apply: `cross-channel.md`

If the channel is not named, ask which one, or infer it from the topic and say which profile you picked. Nothing auto-publishes, no number or claim is ever invented, the truth gate in `/yt-truth` must pass before render or upload, and reporting stays concise and results-first.


The retention graph is the only honest feedback YouTube gives you. Almost nobody exports it.

```bash
python3 retention.py retention.csv --duration 600
python3 retention.py retention.csv --transcript transcript.srt
```

Getting the file: Studio -> a video -> Analytics -> Engagement -> the audience-retention chart ->
the download icon -> "Audience retention".

## Three different problems

- **HOOK LEAK** - what is lost in the first 30 seconds. Under 25% is healthy. This is always the
  first thing to fix and it is always the first fifteen seconds of script, never the edit.
- **CLIFFS** - single steep drops. A cliff is a moment: a topic change with no signposting, a
  sponsor read, a long setup. With `--transcript` the tool prints what was being said there, which
  is what makes the report actionable instead of interesting.
- **SLIDE** - the steady bleed across the middle. A flat slide is pacing. The fix is cutting, not
  rewriting.

## What to hand back

Name the single biggest leak and one change for it. Not a list of five. Then, only if asked, the
rest. And if the hook leak is healthy and the slide is flat, say the video is fine and the problem
is packaging - send them to `/yt-package`.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
