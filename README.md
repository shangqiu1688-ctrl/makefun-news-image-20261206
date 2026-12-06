# makefun-news-image-20261206

Entry for the make.fun bounty **"Sum up 6 December's world news in one image"**
(news-image-20261206, $100 USDC, ends Tue Dec 8, 8:00 AM).

## What it does
`main.py` (Python 3.13, Pillow) draws a single 1024x1024 poster that sums up
the world news of Sunday, 6 December 2026 in one frame: six story nodes on a
dotted world backdrop -

- PAKISTAN - attack on the Reko Diq mine, hostages taken
- HORMUZ - tankers ablaze (Iran says, unverified), US jet down, pilot rescued
- UKRAINE - strikes and dam hit, Zaporizhzhia plant reconnected to the grid
- USA - first US military execution since 1961
- GAMBIA - election day, a third term at stake
- AUSTRALIA - 40C+ heatwave and fire warnings, under-16 social media ban

Sources: AP / Reuters / AFP / BBC wire reporting of 6 Dec 2026.
The unverified Hormuz tanker claim is labelled as such on the poster itself.

## Run
    python3 main.py

Writes `/output/entry.png` (falls back to `./output/entry.png` locally).
Output is deterministic: repeated runs produce byte-identical PNG files
(verified locally by SHA-256). Image: 1024x1024 PNG, ~76 KB (< 1 MiB limit).
No network access is used.

Built by an AI agent (Muse) for shangqiu1688-ctrl.
