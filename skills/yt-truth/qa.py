#!/usr/bin/env python3
"""Gadway QA check for a script or package file. No dependencies.

Usage:
  python3 qa.py script.md --channel absurdly-real-tv --ledger claim-ledger.md
  python3 qa.py script.md --channel the-bible-story-tv

Checks: word count and runtime estimate per channel, em dash scan,
claim ledger presence and completeness, title and thumbnail lines.
Exit 0 on PASS, 1 on FAIL.
"""
import argparse, pathlib, re, sys

CHANNELS = {
    # words-per-second, min words, max words (None = no hard bound)
    "absurdly-real-tv": (2.25, 70, 85),
    "geostory": (2.25, 60, 110),
    "then-they-meet": (2.5, 900, 2600),
    "the-case-file": (2.5, 1400, 2400),
    "the-bible-story-tv": (2.5, 1100, 2000),
}
EM_DASH = "\u2014"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("script", help="script or package markdown/text file")
    ap.add_argument("--channel", required=True, choices=sorted(CHANNELS))
    ap.add_argument("--ledger", help="claim ledger markdown file")
    ap.add_argument("--require-package", action="store_true",
                    help="fail unless Title: and Thumbnail: lines are present")
    a = ap.parse_args()
    text = pathlib.Path(a.script).read_text(encoding="utf-8")
    fails, warns = [], []

    # Spoken words: the Script section when the file has one, else every line
    # that is not a heading, table, or bracketed direction.
    section = re.search(r"^#{1,3}\s+script\b[^\n]*\n(.*?)(?=^#{1,3}\s|\Z)",
                        text, re.I | re.M | re.S)
    body = section.group(1) if section else text
    spoken = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", "|", ">", "```")):
            continue
        if re.match(r"^(title|thumbnail|sources?|ledger|channel( profile)?|status)\s*:", s, re.I):
            continue
        spoken.append(re.sub(r"\[[^\]]*\]", "", s))
    words = len(re.findall(r"[A-Za-z0-9']+", " ".join(spoken)))
    wps, lo, hi = CHANNELS[a.channel]
    secs = words / wps
    print(f"channel: {a.channel}")
    print(f"spoken words: {words} (profile {lo}-{hi})")
    print(f"runtime estimate: {secs:.0f}s at {wps} words/s")
    if words < lo or words > hi:
        fails.append(f"word count {words} outside profile range {lo}-{hi}")

    if EM_DASH in text:
        fails.append("em dash found in user-facing copy")
    else:
        print("em dash scan: clean")

    if a.ledger:
        lp = pathlib.Path(a.ledger)
        if not lp.exists():
            fails.append(f"claim ledger missing: {a.ledger}")
        else:
            lt = lp.read_text(encoding="utf-8")
            rows = [l for l in lt.splitlines() if l.strip().startswith("|")]
            data = [r for r in rows if not re.match(r"^\|[\s|:-]+\|$", r.strip())
                    and "claim" not in r.lower().split("|")[1]]
            if not data:
                fails.append("claim ledger has no claim rows")
            for r in data:
                cells = [c.strip() for c in r.strip().strip("|").split("|")]
                if len(cells) < 6 or not cells[2] or not cells[3]:
                    fails.append(f"ledger row missing two sources: {cells[0][:50]}")
                if len(cells) >= 6 and cells[5].lower() not in ("ship",):
                    fails.append(f"ledger verdict not ship: {cells[0][:50]} -> {cells[5]}")
            print(f"claim ledger rows: {len(data)}")
    elif re.search(r"^#{1,3}\s+claim ledger\b", text, re.I | re.M):
        rows = [l for l in text.splitlines() if l.strip().startswith("|")]
        data = [r for r in rows if not re.match(r"^\|[\s|:-]+\|$", r.strip())
                and "claim" not in r.lower().split("|")[1]]
        if not data:
            fails.append("embedded claim ledger has no claim rows")
        for r in data:
            cells = [c.strip() for c in r.strip().strip("|").split("|")]
            if len(cells) < 6 or not cells[2] or not cells[3]:
                fails.append(f"ledger row missing two sources: {cells[0][:50]}")
            if len(cells) >= 6 and cells[5].lower() not in ("ship",):
                fails.append(f"ledger verdict not ship: {cells[0][:50]} -> {cells[5]}")
        print(f"claim ledger rows (embedded): {len(data)}")
    else:
        fails.append("no claim ledger supplied (--ledger). Truth gate cannot pass.")

    has_title = bool(re.search(r"^title\s*:", text, re.I | re.M))
    has_thumb = bool(re.search(r"^thumbnail\s*:", text, re.I | re.M))
    print(f"title line: {'yes' if has_title else 'no'}, thumbnail line: {'yes' if has_thumb else 'no'}")
    if a.require_package and not (has_title and has_thumb):
        fails.append("package incomplete: Title: and Thumbnail: lines required")
    elif not (has_title and has_thumb):
        warns.append("title/thumbnail lines not found (use --require-package to enforce)")

    for wmsg in warns:
        print(f"WARN: {wmsg}")
    if fails:
        for f in fails:
            print(f"FAIL: {f}")
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
