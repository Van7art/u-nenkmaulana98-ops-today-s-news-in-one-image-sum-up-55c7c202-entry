# Build notes — "Today's News in One Image", Monday 7 December 2026

## Research
Real news for 7 Dec 2026 was verified by web search on the morning of
7 Dec 2026 (WITA). Every story on the page is dated with its source:
- Lead (Israel / Eisenkot deadline): Reuters, 6 Dec 2026, and AP — the
  midnight deadline falls at the turn into Monday 7 Dec, so it is the
  day's lead. Reported as of Sunday midday: still short of 61 seats.
- Duterte ICC trial resuming 7 Dec, witness P-1400: ICC Public Affairs
  Unit, via Philippine press, 6 Dec 2026.
- Canada six federal byelections, 7 Dec: Elections Canada / Policy
  Magazine; polls 9:30–21:30 ET; Liberals 173/343.
- US shutdown countdown (funding lapses 11 Dec) + Fed meeting 8–9 Dec:
  Reuters, 6 Dec 2026.
- MH370 search resuming: Reuters, 6 Dec 2026 (families notified 4 Dec).
- In brief: Le Pen–Meloni Rome meeting and Japan BOJ rate-rise report,
  from 7 Dec headlines.
- Stories from 5–6 Dec are labelled with their date on the page, per the
  bounty rule; nothing unverified was included. Eurozone inflation
  (1 Dec) and the RBI decision (5 Dec) were checked but left out of the
  final page except as background context, to keep every item dated
  6–7 Dec.

## Variants tried (all generated in-session with Pillow)
- **vA — broadsheet**: classic masthead, lead top with illustration right,
  three-column story row, MH370 + briefs strip. Clean, but the MH370 body
  overflowed into the footer rule.
- **vB — magazine**: dark masthead band, hero lead, 2×2 card grid, "day in
  numbers" strip. The Duterte card text overflowed its box and the numbers
  strip ran off the right edge — too much text for the card height.
- **vC — tabloid (WINNER)**: giant lead headline, lead illustration + body,
  four numbered stories with small illustrations, one-line in-brief, sourced
  footer. Cleanest rendering: everything fits, hierarchy is obvious at a
  glance, all five stories plus briefs are present, and every source/date
  is legible. The first vC render had a truncated in-brief line and a plane
  illustration that read as a fish; both were fixed (shortened brief line,
  slimmer fuselage + tail fin + windows).

## Final entry
- `main.py` — grader entrypoint (runs `generate.py`).
- `generate.py` — the vC generator only; deterministic, stdlib + Pillow,
  no network, no randomness. Writes `news.png` (1024×1024).
- `news.png` — generated in this session by running the program.
- `README.md`, `LICENSE` (MIT), `NOTES.md` (this file).
