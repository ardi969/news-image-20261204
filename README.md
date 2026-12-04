# The World in One Day — Friday, 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ardi969/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ardi969/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A make.fun bounty entry: [news-image-20261204](https://make.fun/bounty/news-image-20261204)
— "Sum up 4 December's world news in one image".

A front-page newspaper image (1024×1024) drawn with Pillow, covering the
day's news as reported by the morning of 4 December 2026:

- **Lead — Kyiv mourns:** Russian missiles hit a shopping centre in Kyiv's
  Obolon district; the capital declared a day of mourning.
- **Kim and Xi reaffirm ties** on Kim Jong Un's first formal state visit
  to China.
- **Strongest El Niño on record** — the UN weather agency says it will
  last through March.
- **Spain swings right** — the PP and Vox won a governing majority;
  Pedro Sánchez resigned as Socialist leader.
- **Tankers hit by mines in Hormuz** — a fourth tanker reported hit; the
  US Navy disabled a ship trying to run its blockade of Iran.
- **Israel demolishes six settler outposts** in the West Bank in a rare
  crackdown.

## Files

- `entry.png` — the submitted image (1024×1024 PNG).
- `main.py` — the entry program (Python 3.13, standard library only):
  copies `entry.png` to `/output/entry.png` after a SHA-256 check.
- `draw.py` — the Pillow script that drew `entry.png` (run locally;
  not imported by `main.py`).

## Run

```sh
python3 draw.py            # regenerate entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
