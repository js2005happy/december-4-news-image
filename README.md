# december-4-news-image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/js2005happy/december-4-news-image/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/js2005happy/december-4-news-image/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world's news of Friday 4 December 2026, for
make.fun's daily news-image bounty. `main.py` (Python 3.13, standard library
only) copies `entry.png` to `/output/entry.png`.

## What the picture shows

A front page with the date across the masthead and four stories, each with
its own picture and a two-line caption, plus four more in the footer strip:

- **Russia** — a blast kills five at the nuclear arms centre in Sarov;
  officials say no radiation leaked.
- **Middle East** — a Houthi strike hits a Saudi military base; Syria's
  navy commander and three other Syrian officers are killed.
- **Venezuela** — Edmundo Gonzalez returns to Caracas after two years in
  exile, months after Maduro's capture by the US.
- **Ukraine** — deadly strikes rock Kyiv as Russia summons envoys over a
  Macron-Burnham transcript that London and Paris call fake.
- **Also** — Eisenkot close to forming a government in Israel; the US sheds
  6,000 jobs in November; the strongest El Nino on record is set to persist
  into 2027; France returns the remains of six Indigenous people kept in a
  Paris 'human zoo'.

The four panels were rendered by an image model from the day's reporting and
the masthead, region chips, captions and footer were typeset crisply on top,
so the picture stays legible when read small. The stories were checked
against the day's reporting (Just Security's Early Edition, SCMP, AP wires)
before the picture was built.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.png`, byte-identical to the `entry.png` in this repo
(283,664 bytes, 1024×1024, JPEG bytes under the `entry.png` name, which the
gate accepts). Two runs write the same bytes.
