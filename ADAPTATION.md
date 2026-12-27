# What Gadway Tech changed

Upstream: [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT, Jake Schincariol), cloned at tip `a2feb21`.

Kept from upstream:
- All 11 `yt-*` skills and their core instructions.
- All 6 Python tools, unchanged in behaviour.
- The 21 hook formulas, the fine print, and the "nothing publishes" gate.
- The original MIT copyright notice in `LICENSE`.

Added or changed by Gadway Tech:
- Rebrand to Gadway YouTube Agent Skill, deep-navy Gadway Tech identity (`#0B1F3A`), plain punctuation with em dashes removed from user-facing copy.
- `profiles/` with locked rules for Absurdly Real TV, GeoStory, Then They Meet, The Case File, plus cross-channel rules.
- A Gadway channel-routing section at the top of every `SKILL.md`: pick the profile first, profile rules override generic defaults.
- `templates/voice.md` rewritten as a multi-channel voice template.
- `.claude-plugin/plugin.json` and `marketplace.json` renamed to the Gadway edition, pointing at this repo.
- README rewritten around the Gadway channels, with upstream credit kept prominent.
- A Gadway Tech copyright line added to `LICENSE` for the adaptation. The upstream notice stays.

## v2 (2026-12-27)
- `install.sh` fixing the profile install path, idempotent, backs up replaced skills, never overwrites voice.md.
- The Bible Story TV profile, truth rule in cross-channel and every profile.
- New `/yt-truth` skill (12th) with claim-ledger template, wired into yt-script and yt-package.
- New `qa.py` tool (7th), posting QA checklist, data-log template wired into yt-audit and yt-plan.
- CI tests, worked examples per channel, CHANGELOG.
