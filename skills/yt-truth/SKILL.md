---
name: yt-truth
description: >-
  Run the truth gate on a script or package before render or upload: claim
  ledger with two reliable sources per claim, documented versus disputed
  versus legend versus speculation, ship, rewrite or drop per claim. Use
  whenever a Gadway video is about to be voiced, rendered or uploaded, or
  when the user asks to fact-check, verify sources, or check a claim.
---

# yt-truth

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


The gate that protects the channels. A hook that needs an exaggeration is a story that gets dropped.

## The ledger

Copy `templates/claim-ledger.md` for the video (installed copy: next to the skills, or in this repo under `templates/`). One row per claim the script makes:

| claim | script line | source 1 | source 2 | status | verdict |
| --- | --- | --- | --- | --- | --- |

- Status is one of: documented, disputed, legend, speculation.
- Verdict is one of: ship, rewrite, drop.
- Two reliable sources minimum per video, and per load-bearing claim. A source is a named publication, record, dataset, court or archive document, peer-reviewed work, or the named scripture text for Bible Story TV. A viral post is not a source.
- Disputed, legend and speculation may ship only when the script says so out loud. Rewrite the line to say it, or drop the claim.
- Numbers in the title, thumbnail and hook face the same gate as numbers in the body.

## Channel adaptations

- Absurdly Real TV: documented record only, legend labelled in the script.
- GeoStory: both sides stated neutrally on disputes, neither as settled fact.
- Then They Meet: speculation labelled, real-science anchor sourced.
- The Case File: sourced, disputed flagged, victims never given a fake voice.
- The Bible Story TV: scripture reference named, KJV or WEB quotes only, no invented verses, tradition labelled as tradition.
- Tutorials: FREE only if truly free end to end, affiliate and sponsored disclosed, no income promises.

## The tool

```bash
python3 qa.py script.md --channel absurdly-real-tv --ledger claim-ledger.md
```

`qa.py` checks word count and runtime against the channel profile, scans for em dashes, and fails when the ledger or title and thumbnail lines are missing. It cannot judge whether a source is reliable. That judgement is this skill's job, and it is not delegable to the tool.

## The gate

No render, no upload, no queue until every row is ship or rewritten to ship. Hand back the ledger, the drops, and the rewrites. Last line: **gate passed, or what is still blocking?**
