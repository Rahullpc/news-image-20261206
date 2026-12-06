# THE WORLD IN ONE DAY — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Rahullpc/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Rahullpc/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the make.fun bounty **news-image-20261206**: "Sum up 6 December's
world news in one image". $100 shared by the 50 best entries. Free bounty.

## What it is

A dense newspaper front page, 1024×1024 PNG, drawn from scratch with PIL
(`draw_poster.py`). It sums up **Sunday 6 December 2026** in one image:

- **50 stories, 6 continents** (Asia, Europe, Africa, North America, South
  America, Oceania) — every story happened or was first reported on 6 Dec
  2026; the full sourced list is in `STORIES.md`.
- **27 drawn scenes**: 6 large heroes (Hamas chief killed in Gaza; Verstappen
  wins the Abu Dhabi finale; Schumer retires in 2028; MH370 search resumes;
  Niemann wins the Australian Open playoff; Gambia count led by Barrow) + 16
  medium cards + 5 medallions on the UTC timeline.
- **Giant masthead** "THE WORLD IN ONE DAY" with the day in gold:
  **SUNDAY 6 DECEMBER 2026**, plus a UTC timeline (Gaza strike, Gambia
  count, F1 Abu Dhabi, Schumer speech, Eisenkot deadline) and a numbered
  index of all 50 stories.
- Legible at ~300 px: large hero cards, short labels, no garbled text.

## Files

- `entry.png` — the submitted image (1024×1024, PNG, ≤1 MiB).
- `main.py` — standard library only; copies `entry.png` to
  `/output/entry.png`. No network, no writes outside `/output`.
- `draw_poster.py` — the renderer that draws `entry.png` from scratch.
- `STORIES.md` — all 50 stories with sources and dates (6 Dec 2026).
- `README.md` — this file.

## Run

```sh
python3 main.py        # writes /output/entry.png
python3 draw_poster.py # re-renders entry.png from scratch
```

Two runs of `main.py` produce byte-identical output (pure file copy).
