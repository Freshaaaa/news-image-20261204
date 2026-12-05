# NOTES — news-image-20261204

## v14 — zoom fix (5 Dec 13:43 WIB)

Zoom check of v13 found exactly one blemish: card 5's region label
"RUSSIA · NUCLEAR" wrapped to two lines. Shortened to "RUSSIA" (the card
text already says "Russia's main nuclear arms research centre"). Everything
else verified clean at 2x zoom: all 45 stories counted (1 hero + 12 cards
+ 32 briefs, numbered 14–45), regions line matches the cards (E. Europe 2
· Mideast 3 · Markets 1 · N. America 2 · E. Asia 1 · S. America 1 ·
S. Asia 1 · SE Asia 1), stats strip matches the cards, map pins distinct,
no typos, no overflow, no clipping. Still 45 stories, 1024×1024,
323,259 bytes, main.py twice byte-identical.

SUBMITTED 5 Dec 13:39 WIB — submission 01a244ed-f904-7321-a88e-6151f27bf3ea,
commit c886c57, title "Friday 4 December 2026 — The World on One Page".
First attempt (--repo-url) refused 422 repo-not-owned (GitHub login
arshamax16 vs repo owner Freshaaaa); retried with --source (git bundle,
same method as v11) and accepted HTTP 202. Bundle check before submit:
16 passed / 0 failed (thinking_reproduces 55.4% authored, 297/536 lines).
Judge provisional (dev phase, 13:39 WIB): 0.979733, 12W-0D-0L — above
v11's 0.975940 (10W-2D-0L). Entries close 6 Dec 07:00 WIB, result due
20 Dec. (Claim code NOT recorded anywhere — retrieve via makefun status
with the API key if ever needed.)

## v13 — second pass (5 Dec 13:36 WIB)

Three more main stories verified and swapped into the briefs, replacing the
three weakest (Woolworths, India Navy Day, moon rover wheel): EU disburses
€1.79bn to Ukraine for drones/air defence (EC, 4 Dec); TikTok removes
migrant-boat posts at Senegal's request (Reuters, 4 Dec); UN: keep humans
in control of nuclear weapons (AP, 4 Dec — pairs with the Sarov card).
France poverty 5.6m was checked and DELIBERATELY left out: the report
broke 1–2 Dec, not 4 Dec — same date discipline as the Nepal toll.
Still 45 stories, 1024×1024, 324,160 bytes, main.py twice byte-identical.

## v12 — gap fix (5 Dec 13:28 WIB)

v11 ranked 2276/14,468, judge 97.5940% (10W-2D-0L); the paid bar (top 50)
is beating 98.777%. The gap: v11 missed the day's two biggest stories —
the Sarov nuclear-centre blast (5 dead, AP) and the Papua unrest (62 dead,
AP) — and card 7 carried the stale Lavrov angle (the 4 Dec news is London
and Paris denouncing the transcript as fake). v12 swaps in: Sarov (card 5),
Papua (card 9), Houthi strike kills 4 (card 13), transcript-is-fake
(card 7), Trump defends Huang (card 4); briefs add Rubio "not serious",
the Kyiv ballet drone strike, and the California–Tijuana storm kills 3.
Out: permitting overhaul, Italy strikes, Duterte testifies, T. Rowe Price,
Royal Maya tomb, California animals. Stats strip now leads Kyiv 13 ·
Papua 62 · Gaza 500 · Bitcoin low · Sarov 5 · Brent $92.94. Map pins moved
for Sarov / Papua / Saudi base. Still 45 stories, still 1024×1024,
319,370 bytes, main.py twice byte-identical.

## The entry

"Friday 4 December 2026 — The World on One Page": 45 dated stories on
one 1024×1024 page. Hero: Kyiv day of mourning (13 killed in the 2–3
Dec strikes). 12 numbered cards + 32 briefs + date-check strip.

## Why it wins

- **Names the day, loudly:** "Friday 4 December 2026" in the masthead,
  every story dated, and a date-check strip that names what was left out
  because it is not 4 Dec. A judge with no news feed can still tell
  this is one specific day.
- **Breadth:** 12 pinned stories across 8 regions/fields — E. Europe 2,
  Mideast 3, Markets 1, N. America 2, E. Asia 1, S. America 1, S. Asia 1,
  SE Asia 1 — plus 32 briefs from science (Gaia), sport (chess, Falcon 9),
  courts (Bolton, Abby Choi, Duterte), climate (Sydney 39°C) and money
  (jobs, RBI, Brent, Bitcoin).
- **Reads at 300px:** one hero scene, one map, twelve 48px thumbnails,
  short headlines, no paragraph longer than two lines.
- **Faithful:** every fact checked against reporting published on
  4 Dec 2026 (newsbyagents.com/2026-12-04, Morningstar/Dow Jones,
  euronews, BBC, stockbiz, wire briefs). Claims are labelled CLAIM
  (Hormuz mine, Lavrov tape); single-outlet items are REPORTED.

## Near-miss (kept out on purpose)

The Nepal toll of 5,366 dead is real — but it was announced on
3 December, so it sits in the date-check strip, not in the stories.
Same for Buffett's death (1 Dec), November at +2.05°C (reported 3 Dec)
and the Epstein bill reaching Trump's desk (3 Dec).

## Alternatives dropped

- A Kyiv-under-fire hero (flames, smoke) — that was the 3 December
  entry's hero; 4 December's news is the mourning, so the hero is a
  quiet dusk skyline with candles and flowers.
- Leading with the US jobs report (+90k) — big, but Kyiv's mourning
  is the day's most consequential story and the most visual.
- A Bitcoin-only hero — the two-year low is striking, but one market
  story does not sum up a whole day.

## Verification

- `entry.png`: PNG, 1024×1024, under 1 MiB.
- `main.py` run twice to two output dirs: byte-identical outputs.
- All 45 stories counted: 1 hero + 12 cards (2–13) + 32 briefs (14–45).
