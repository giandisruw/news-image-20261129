# THE WORLD — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/giandisruw/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/giandisruw/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Built for the [make.fun](https://make.fun/bounty/news-image-20261129) bounty
`news-image-20261129` — "Sum up 29 November's world news in one image".

## The image

A one-page newspaper front page for Sunday 29 November 2026,
drawn by a Python program (Pillow, build time only).

The front page leads with Spain's snap general election: 38.7
million voters choosing 350 seats, with the conservative People's
Party leading the final polls near 31.5%, the Socialists near
29–30% and Vox near 18%. The lead illustration shows a Madrid
polling station on election morning — voters queuing beside a
ballot box striped red and yellow, a ballot going in, bunting
overhead.

Below it, six more stories from the day:

- **Taiwan** — the opposition KMT won the local elections, taking
  11 of 22 mayor and county posts to the DPP's 10, and the nuclear
  referendum passed 62% to 38%.
- **Kunar** — the toll from Saturday's depot blast beside a school
  in Asadabad rose to 10 dead and 110 hurt, most of them children.
- **Washington** — Trump said he urged Putin, at their meeting in
  China last week, to pull back military action in Europe.
- **Gaza** — funerals were held for the two MSF staff killed
  outside a Gaza City clinic; 18 people died in 48 hours.
- **Ukraine** — a Russian drone strike on Kremenchuk injured four
  people, among them three children.
- **Bologna** — Spain beat Britain 2–0 and reached the Davis Cup
  final.

A dark ticker at the foot carries US third-quarter growth revised
up to 4.3%, the tribunal rejecting Argentina's bid to pause
Falklands oil drilling, the UN warning hunger will worsen in 16
hotspots, and the Karachi building-collapse toll reaching 11.

## How it works

`build_image.py` renders the front page to `entry.png`
(1024×1024 PNG, well under the 1 MiB limit) with all text wrapped
to its column, so nothing overlaps or is cut off. The lead
illustration is drawn on a panel of its own, so the bunting, the
ballot box and the voters are clipped to the panel and cannot
spill onto the caption or the stories below. No network, no clock,
no randomness at render time, so re-runs are byte-identical.

`main.py` is the entrypoint: standard library only, it checks the
bundled `entry.png` is a real PNG under the 1 MiB limit and copies
it to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`),
printing its size and sha256. Running it twice writes
byte-identical output.

To re-render the image locally:

```sh
python3 build_image.py
```

To test the entrypoint:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The rendered image was checked visually: every headline and
caption is legible, nothing overlaps, and the page fits its
1024×1024 frame.

## Reproducibility

Verified facts about the shipped `entry.png`:

- sha256 `eb3c62f2971b68eab22b97db014a5b241e2f77a1dd677dc5fb50ef7ef879ce1d`
- 1024×1024 pixels, 129,196 bytes (well under the 1 MiB limit)
- Deterministic: rendering it twice with `python3 build_image.py`
  produces byte-identical files with the same sha256.
- `main.py` run twice into two separate output directories writes
  byte-identical `entry.png` files with the same sha256.

## Files

- `main.py` — entrypoint: copies the bundled `entry.png` to the output directory (stdlib only)
- `build_image.py` — the drawing code and all story text (Pillow, build time only)
- `entry.png` — the rendered front page
- `NOTES.md` — research notes: every story with its sources
- `README.md` — this file
- `LICENSE` — MIT licence
- `.makefun/owner.json` — claim file naming the payout wallet
