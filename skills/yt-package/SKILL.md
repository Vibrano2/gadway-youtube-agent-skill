---
name: yt-package
description: >-
  Write and lint the title and thumbnail for a YouTube video as one pairing,
  checking truncation, duplication and vagueness before publish. Use for
  "title ideas", "what should I call this", "thumbnail text", "my CTR is
  bad", packaging, or any request to rename or repackage an existing video.
---

# yt-package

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


The title and the thumbnail are ONE unit. Writing them separately is why most packaging fails: the
thumbnail repeats the title, and half the click surface says the same thing twice.

```bash
python3 title.py --title "..." --thumb "AI RAN IT"
python3 title.py titles.txt            # one per line, ranked
```

## Before you write

1. Read `~/.claude/youtube/voice.md` if it exists. That is the user's voice profile: how they talk
   on camera, the words they never use, who they are talking to, what they will not claim. If it
   does not exist, ask for **three of their own videos**, read or transcribe them, infer the voice,
   and write the file. A script in the wrong voice is worse than no script, because they have to
   read it out loud.
2. Never invent a number, a result or a source. If a figure would strengthen it and you do not have
   one, ask for it or write the line without it.

## Rules the tool enforces, and why

- **60 characters** is where desktop search truncates, **40** is a mobile home feed. Both are
  reported because they fail differently: a desktop cut loses the tail, a mobile cut can lose the
  subject.
- **The thumbnail must not repeat the title.** Different words, same promise.
- **Three words maximum on the thumbnail.** At feed size a fourth word is a grey smear.
- **A number, a name or a date** beats every adjective available to you.
- **Two all-caps words is the ceiling** before a title reads as spam.

## Write ten, keep two

Generate ten titles, run them all through `title.py`, show the user the top three with their scores
and the specific issue on each. For the winner, write the thumbnail brief: the expression, the
framing, the three words, and what the background has to do to hold contrast at feed size.

## Gadway truth gate

Title, thumbnail text and hook numbers face the same gate as the script. Run `/yt-truth` on the package: no exaggerated number or outcome for the click, disputed or legend claims labelled, Bible Story TV packages name the story and reference honestly. If the package needs a claim the ledger dropped, the package changes, not the ledger.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
