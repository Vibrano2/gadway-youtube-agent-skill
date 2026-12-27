# Changelog

## v2.0.1 (2026-12-27)
- Absurdly Real example fixed: full script inside the 70-85 word profile, complete thumbnail line.
- qa.py counts only the Script section when a package file has one, and accepts an embedded claim ledger.
- CI now runs qa.py on the Absurdly Real example and requires PASS.

## v2.0.0 (2026-12-27)
- Installer fix: `install.sh`, profiles land where routing resolves, backups, voice.md preserved.
- The Bible Story TV profile added (6 profiles total), routing updated in every skill.
- Truth rule (2026-12-27) in cross-channel and every profile, adapted per channel.
- New skill `/yt-truth` (12 skills) with claim-ledger template, gate before render or upload.
- New tool `skills/yt-truth/qa.py` (7 tools): word count, runtime, em dash scan, ledger and package checks.
- Posting QA checklist and data-log templates, kill or continue rule after 10 videos per channel.
- CI workflow, worked examples for all 5 channels.

## v1.0.0 (2026-12-26)
- Gadway Tech adaptation of Jakeschincariol/youtube-agent-skill (MIT): 11 skills, 6 tools, 4 channel profiles plus cross-channel.
