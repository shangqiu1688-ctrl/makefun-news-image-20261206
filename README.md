# makefun-news-image-20261206

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/shangqiu1688-ctrl/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/shangqiu1688-ctrl/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty **"Sum up 6 December's world news in one image"** ([make.fun/bounty/news-image-20261206](https://make.fun/bounty/news-image-20261206)).

## Overview

`entry.png` is a 1024×1024 editorial news poster summarizing six major world news stories from **Sunday, 6 December 2026** on a cream paper background (`#f7f2e6`) with a coarse dotted world-map backdrop, dark ink typography, and a single red accent colour:

1. **PAKISTAN** — *REKO DIQ MINE ATTACKED*: Gunmen storm the copper-gold mine and seize hostages; the $7bn project halts.
2. **HORMUZ** *(IRAN SAYS — UNVERIFIED)* — *TANKERS ABLAZE, JET DOWN*: Iran says two tankers are on fire (unverified); a US F-16 crashes and the pilot is rescued.
3. **UKRAINE** — *STRIKES, DAM HIT, PLANT BACK*: Attacks hit the Kaniv dam area; the Zaporizhzhia nuclear plant is reconnected to the grid.
4. **USA** — *FIRST MILITARY EXECUTION SINCE 1961*: A US soldier is executed by firing squad, a first in 65 years.
5. **GAMBIA** — *ELECTION DAY*: Voters decide whether President Barrow wins a third term.
6. **AUSTRALIA** — *40C HEATWAVE, FIRE ALERTS*: Extreme heat and fire warnings; the under-16 social media ban looms.

## Sources

Reporting from **AP**, **Reuters**, **AFP**, and **BBC** on **6 Dec 2026**. The unverified Hormuz tanker claim is explicitly labelled `(IRAN SAYS — UNVERIFIED)` on the poster itself.

## How `main.py` works

`main.py` uses only the Python 3.13 standard library (`os`, `shutil`, `pathlib`) with no third-party packages and no network access. When executed, it reads `entry.png` from its own directory, resolves the output directory from `MAKEFUN_OUTPUT_DIR` (defaulting to `/output`), creates the directory if needed, and copies the image to `<outdir>/entry.png`.

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Output is deterministic (byte-identical across runs), 1024×1024 PNG, and ~117 KB (under the 1 MiB limit).

## Building the poster locally

`build_poster.py` uses Pillow locally to render `entry.png` in the repository root:

```bash
python3 build_poster.py
```
