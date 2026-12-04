"""News-image entry for make.fun competition news-image-20261204.

The entry is a single 1024x1024 PNG, "Friday 4 December 2026 — The
World on One Page": a dense front page summing up Friday 4 December
2026 in 45 dated stories, in the format the series' winners use.

Layout (top to bottom):
  * Masthead naming the day, a red subline of the top headlines, a
    six-number stats bar (13 Kyiv dead, RBI 5.5% -> 6%, 500 Gaza
    troops, Bitcoin two-year low, 15 years sought for Bolton,
    Brent $92.94) and a region count (E. Europe 2, Mideast 2,
    Markets 2, N. America 2, E. Asia 1, S. America 1, S. Asia 1,
    W. Europe 1, SE Asia 1 = 13 pinned stories).
  * Hero — KYIV MOURNS: a quiet dusk skyline of Kyiv with a
    memorial of lit candles and flowers. The capital marks a day of
    mourning after 13 are killed in the 2-3 December strikes; the
    Obolon mall and the National Opera were hit, and opera bass
    Oleksandr Melnyk is among the dead. Beside the hero, a world map
    (WHERE IT HAPPENED) pins stories 1-13 to their places, with a
    key; the Global story (11, Bitcoin) is pinned in the open
    Atlantic.
  * Twelve numbered story cards (2-13), each with a 48px drawn scene
    (tanker and mine, train, chip, Capitol dome, flag, phone,
    bank, picket sign, blue helmets, falling coin, courthouse,
    microphone), a region label, a status pill (CONFIRMED / REPORTED
    / CLAIM) and its outlet: Hormuz tanker claim, Kim home at dawn,
    Nvidia on the Hill, Trump permitting overhaul, Gonzalez returns,
    Lavrov tape claim, RBI to 6%, Italy strikes, Gaza force of 500,
    Bitcoin two-year low, Bolton sentenced, Duterte testifies.
  * Also on Friday 4 December — 32 more dated stories, each with
    its source, numbered 14-45 in three columns: US jobs +90k,
    Paris shadow-fleet talks, Serbia boycott, EU asylum pool,
    Berlin summons ambassador, IRIS-T missiles, Gaia Milky Way map,
    Patriot radar destroyed in Bahrain, GOP Senate on Iran war,
    Minnesota flip, Anthropic Nasdaq-100, Cloudflare post-quantum,
    T. Rowe Price, Woolworths, Sydney 39C, Gambia cooling-off,
    India Navy Day, two Falcon 9 launches, Sindarov leads Gukesh,
    Hanukkah, TSMC Arizona, Reagan forum, Brazil STF, Brent/WTI,
    Salvadoran troops in Haiti, Canada C-39, Abby Choi verdict,
    Maya tomb, Borno IED, moon rover wheel theft, California
    floods, billionaires at a record high.
  * Date check: every story is from Fri 4 Dec 2026; the strip names
    what was left out because it is not 4 Dec (Buffett dies Dec 1,
    Nepal toll 5,366 Dec 3, November +2.05C Dec 3, Epstein bill at
    Trump's desk Dec 3).
  * Legend for the status pills; scenes are drawings, not photos.

Every fact on the image was checked against reporting published on
4 December 2026 (newsbyagents.com/2026-12-04, Morningstar/Dow Jones,
euronews, BBC, stockbiz and wire briefs) before it was drawn;
nothing on the page is invented or speculative. The one near-miss is
recorded in NOTES.md: the Nepal toll of 5,366 is real, but it was
announced on 3 December, so it is in the date-check strip, not in
the stories.

The image itself is drawn by poster.html in this repository (flat
vector art + real text, no photographs, no generated imagery) and was
rendered to entry.png with a headless browser at exactly 1024x1024.
This program only copies those bytes to the output directory: no
network, no randomness, no timestamps — two runs write identical
bytes.
"""

import os
import sys
from pathlib import Path

ENTRY = "entry.png"


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / ENTRY
    data = src.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png exceeds the 1 MiB cap")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / ENTRY
    dst.write_bytes(data)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
