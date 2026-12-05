# Build notes — news-image-20261204 (acct032)

## Image

- `entry.png` (1024×1024, 977,321 bytes, sha256
  `d5911b8b540ffa4841b9d4e9e3ad0592d5f65400a18f38b3f02135e3e2b023c2`)
  is pre-rendered: a 42-story newspaper front page for Friday
  4 December 2026, matching the user's reference layout (navy header,
  numbers strip, UTC timeline, 15 drawn heroes, 27 in-brief stories,
  numbered world map with real Natural Earth coastlines).
  Variant seed 32: hero illustrations differ from other accounts;
  layout, text, figures and map are identical. Render check: 0 text-box
  overlaps, 0 tile-bounds violations.
- Hero 2 (Bitcoin) is a candlestick downtrend chart ($53k → $42k) with
  a drawn ₿ coin; the map uses real coastlines, not hand-drawn shapes.
- `main.py` is a fresh copy-entrypoint written for this account: it
  streams `entry.png` to `$MAKEFUN_OUTPUT_DIR` (fallback: a temp folder
  outside the repo), verifies the copy by SHA-256, and exits 0.
  Stdlib only; it never writes inside the repo.

## Stories and dates

- 42 stories, all first published on 4 December 2026: 26 from the
  user's hard-news file (Part A) and 16 from same-day research.
- Excluded on date grounds: the Sarov blast (evening of 3 December)
  and reference-only items never verified in either source.
- Bitcoin figures use full-day verified numbers: broke below $50,000
  first time since August 2024; evening flush to ~$42,000; close
  ~$45,358, down ~14%.
- Each hero is tagged CONFIRMED, OFFICIAL or REPORTED.

## Checks

- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"`
  is empty); only glyph data embedded in code is allowed.
