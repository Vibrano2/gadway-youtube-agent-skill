# Gadway YouTube Agent Skill

![Gadway Tech](https://img.shields.io/badge/Gadway%20Tech-YouTube%20Agent%20Skill-0B1F3A)
![Skills](https://img.shields.io/badge/skills-12-0B1F3A)
![Tools](https://img.shields.io/badge/python%20tools-7-0B1F3A)
![License](https://img.shields.io/badge/license-MIT-0B1F3A)

Twelve Claude skills that run a YouTube channel, adapted for Gadway Tech and its channels. Free, MIT, no signup, no API key, nothing to connect.

**Credit first:** this is a Gadway Tech adaptation of [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) by [Jake Schincariol](https://opusjake.ai), used under the MIT licence. The original eleven skills and six Python tools originate there. Gadway added the twelfth skill, the seventh tool, and the channel system. What Gadway Tech added is the channel system below: profiles, routing, and rules wired into every skill. See [ADAPTATION.md](ADAPTATION.md) for exactly what changed.

**Nothing gets published until you do it.** These skills write, score and package. You upload.

## The Gadway channels

Every skill starts by picking a channel profile. Profile rules override generic defaults.

| profile | channel | format in one line |
| --- | --- | --- |
| [absurdly-real-tv.md](profiles/absurdly-real-tv.md) | Absurdly Real TV | Vertical strange-history Shorts, 70 to 85 word Roger scripts, documented record only |
| [geostory.md](profiles/geostory.md) | GeoStory | 9:16 geopolitics map shorts, neutral on disputes, no captions or music bed |
| [then-they-meet.md](profiles/then-they-meet.md) | Then They Meet | Long-form speculative evolution, real-science anchor, speculation labelled |
| [the-case-file.md](profiles/the-case-file.md) | The Case File | Cinematic documentary true crime, heists and escapes, CASE #001 thumbnails |
| [the-bible-story-tv.md](profiles/the-bible-story-tv.md) | The Bible Story TV | Long-form dialogue Bible stories, scripture reference, KJV/WEB only |
| [cross-channel.md](profiles/cross-channel.md) | All channels | Nothing auto-publishes, never fake data, cost first, results-first reporting |

## Install

Paste this into Claude:

```
https://github.com/Vibrano2/gadway-youtube-agent-skill

Install this skill, then confirm /yt-script works.
```

Or do it yourself:

```bash
git clone https://github.com/Vibrano2/gadway-youtube-agent-skill.git
cd gadway-youtube-agent-skill
./install.sh            # installs to ~/.claude/skills, backs up replaced yt-* skills
./install.sh ~/workspace/custom-skills   # or any skills directory
```

The installer puts profiles in `gadway-yt-profiles/` next to the skills, where routing resolves, and never overwrites an existing `~/.claude/youtube/voice.md`.

Or as a plugin:

```
/plugin marketplace add Vibrano2/gadway-youtube-agent-skill
/plugin install gadway-youtube-agent
```

Project-local instead of global: copy the same folders into your repo's `.claude/skills/`. No Claude Code at all? Paste any single `SKILL.md` at the top of a chat and it runs as a mode. You lose the seven Python tools, which is most of the point of `/yt-script`, `/yt-retention` and `/yt-edit`, but the rest works.

Then spend ten minutes on [`templates/voice.md`](templates/voice.md). Copy it to `~/.claude/youtube/voice.md` and fill in one section per channel. Every skill reads that file plus the channel profile.

## The twelve

| command | what it does |
| --- | --- |
| `/yt-script` | One idea into a script. Five hooks off [21 formulas](skills/yt-script/hooks.json), scored, then the spoken script with the retention beats marked. |
| `/yt-package` | Title and thumbnail as one pairing, linted for truncation, duplication and vagueness. |
| `/yt-edit` | A transcript into an edit decision list: dead air, filler cues, retakes, with timecodes. |
| `/yt-comment` | The comment section triaged into four piles, then replies in your voice. Says which one to pin. |
| `/yt-plan` | A week that fits the hours you actually have. One anchor, one cheap one, three Shorts. |
| `/yt-viral` | What is working in your niche, ranked by multiple over each channel's own median. |
| `/yt-retention` | Your retention export read properly: hook leak, the cliffs, the slide, and what to change. |
| `/yt-shorts` | The Shorts already inside a long video, with a new first line written for each. |
| `/yt-seo` | The description, the tags that are worth having, and the three queries this should win. |
| `/yt-chapters` | Chapters from a transcript, validated against YouTube's own rules so they render. |
| `/yt-truth` | The truth gate: claim ledger, two reliable sources, documented versus disputed versus legend versus speculation, ship, rewrite or drop. Must pass before render or upload. |
| `/yt-audit` | The whole channel, ending in ONE fix rather than twenty. |

## The seven tools

Every one of these runs on a clean Python 3 with no dependencies. They are the reason the skills are not just prompts.

```bash
python3 skills/yt-script/hookscore.py --hook "one line"        # 5-property hook panel
python3 skills/yt-package/title.py --title "..." --thumb "..." # title + thumbnail linter
python3 skills/yt-edit/deadair.py transcript.srt               # edit decision list
python3 skills/yt-chapters/chapters.py transcript.srt          # validated chapters
python3 skills/yt-retention/retention.py retention.csv         # where they left, and why
python3 skills/yt-viral/swipe.py collected.json --min 2.0      # outliers by own-channel multiple
python3 skills/yt-truth/qa.py script.md --channel absurdly-real-tv --ledger claim-ledger.md  # Gadway QA gate
```

## The fine print

**It does not publish.** Every skill ends in a block you copy and a question: ship it, or change it? Anything that claims to run your channel unattended should be read with that distinction in mind.

**`hookscore.py` is a heuristic, not a predictor.** The panel was built and calibrated against 74 real short-form hooks (the first 15 seconds of auto-captions, top-8 and bottom-8 by views across five channels). It separates deliberately bad hooks from real ones well. It separates a given creator's hits from their own misses barely at all. A low score is a reason to look again; a high score is not a promise.

**The formula classifier is about the words, not the result.** When `/yt-viral` says a title used The Statistic, that is a judgement about the title you can see, not a claim about why the video got its views.

**`/yt-viral` reads, it does not scrape.** Public listings only. It never logs in as you and never touches your credentials.

**Tags barely matter** and this pack says so instead of selling you a tag generator.

**Nothing invents a number.** If a skill wants a figure it does not have, it asks you for it or writes the line without it. On Gadway channels that extends to history, geopolitics, science and crime claims: documented record, disputed details flagged, speculation labelled.

## Licence

MIT. Use it, change it, ship it. Original copyright Jake Schincariol, Gadway adaptation copyright Gadway Tech. See [LICENSE](LICENSE).

## Truth gate, QA and data log (v2)

Every Gadway video passes `/yt-truth` before render or upload: claim ledger from [`templates/claim-ledger.md`](templates/claim-ledger.md), two reliable sources, documented fact separated from legend, disputed claims and speculation in the script itself, unverifiable claims dropped. [`templates/posting-qa-checklist.md`](templates/posting-qa-checklist.md) covers stills approval, thumbnails one by one, master and 720 copies, audio levels, Buffer states and the manual pinned comment. Performance goes in [`templates/data-log.csv`](templates/data-log.csv) with real numbers only. Worked examples per channel live in [`examples/`](examples/).
