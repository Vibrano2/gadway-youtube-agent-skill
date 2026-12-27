---
name: yt-script
description: >-
  Write a YouTube video script from a raw idea - hook options off 21
  formulas, scored, then the full spoken script with the retention beats
  marked. Use whenever the user wants a video script, a hook, an opening
  line, "what should I say", "write my next video", or is about to record
  and does not have the first fifteen seconds yet.
---

# yt-script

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


One idea into a script somebody finishes.

Two tools live in this folder and both actually run. Use them. Do not eyeball the hook.

```bash
python3 hookscore.py hooks.txt              # rank your hook options
python3 hookscore.py --hook "one line"      # score a single one
```

## Before you write

1. Read `~/.claude/youtube/voice.md` if it exists. That is the user's voice profile: how they talk
   on camera, the words they never use, who they are talking to, what they will not claim. If it
   does not exist, ask for **three of their own videos**, read or transcribe them, infer the voice,
   and write the file. A script in the wrong voice is worse than no script, because they have to
   read it out loud.
2. Never invent a number, a result or a source. If a figure would strengthen it and you do not have
   one, ask for it or write the line without it.

## The shape

**The first 15 seconds is the whole job.** It does three things or the video leaks: confirm the
click the title promised, open a question the viewer cannot close, and prove the payoff exists.

1. **Hook.** Write FIVE against [the 21 formulas](hooks.json), run them through `hookscore.py`,
   keep the top two, and show the user both with their scores. Never hand over one hook.
2. **The turn** (0:15-0:45). Say what the video is going to do, in one sentence, and start doing it.
   No channel intro, no "before we get started", no subscribe pitch. Those are the single most
   common cause of the 0:30 cliff.
3. **The body.** One idea per beat. Mark each beat with what is ON SCREEN, not just what is said -
   a talking head with nothing to look at is a podcast.
4. **The payoff.** Deliver the thing the hook promised, explicitly, and say that you are delivering
   it: "that is the prompt, it is in the description".
5. **The close.** One ask. Not three.

## What to hand back

- the two best hooks with their scored panels
- the script, beat by beat, with `[ON SCREEN: ...]` on every beat
- the runtime estimate at 150 words per minute
- one line naming which formula the winning hook used and why it fits this idea

## Gadway truth gate

Before this script is voiced or rendered, run `/yt-truth`: claim ledger with two reliable sources, documented separated from legend, disputed and speculation in the spoken lines, unverifiable claims dropped. Then `../yt-truth/qa.py` for word count, runtime and em dash scan. A script without a passed gate is a draft, not a deliverable.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
