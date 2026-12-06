#!/usr/bin/env python3
"""Build script that generates the deterministic 1024x1024 news poster entry.png.

Uses Pillow locally; main.py only uses the Python standard library to copy entry.png.
"""
from __future__ import annotations

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024

# Palette: cream paper, dark ink, one red accent
BG = (247, 242, 230)              # #f7f2e6
PANEL_BG = (252, 248, 239, 192)   # translucent cream-white for map visibility
INK = (24, 22, 19)                # #181613
SUB_INK = (40, 36, 30)            # #28241e
RED = (188, 32, 32)               # #bc2020
MAP_DOT = (186, 172, 146)         # warm sepia dot-grid colour for world map

# Coarse 48x22 world-map silhouette (1 = land, 0 = ocean)
WORLD_GRID = [
    "000000000000000000000000000000000000000000000000",
    "000111111000000000111000000000000000000000000000",
    "001111111110000001111100001111111111111110000000",
    "011111111111000000111000111111111111111111110000",
    "011111111110000000000001111111111111111111111000",
    "001111111100000000000011111111111111111111100000",
    "000111111000000000000011111111111111111111000000",
    "000011110000000000000001111111111111111110000000",
    "000001110000000000000011111111111111111100000000",
    "000000111000000000000111111111111111111000000000",
    "000000011110000000000111111110111111110000000000",
    "000000001111100000000111111100011111000000000000",
    "000000000111111000000011111100001110000000000000",
    "000000000111111100000001111000000100110000000000",
    "000000000011111100000001111000000000111100000000",
    "000000000011111000000001110000000000011111000000",
    "000000000011110000000000110000000000011111100000",
    "000000000001100000000000100000000000001111100000",
    "000000000001100000000000000000000000000111000000",
    "000000000001000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000",
]

STORIES = [
    {
        "place": "PAKISTAN",
        "badge": None,
        "headline": "REKO DIQ MINE ATTACKED",
        "summary": "Gunmen storm the copper-gold mine and seize hostages; the $7bn project halts.",
    },
    {
        "place": "HORMUZ",
        "badge": "(IRAN SAYS — UNVERIFIED)",
        "headline": "TANKERS ABLAZE, JET DOWN",
        "summary": "Iran says two tankers are on fire (unverified); a US F-16 crashes and the pilot is rescued.",
    },
    {
        "place": "UKRAINE",
        "badge": None,
        "headline": "STRIKES, DAM HIT, PLANT BACK",
        "summary": "Attacks hit the Kaniv dam area; the Zaporizhzhia nuclear plant is reconnected to the grid.",
    },
    {
        "place": "USA",
        "badge": None,
        "headline": "FIRST MILITARY EXECUTION SINCE 1961",
        "summary": "A US soldier is executed by firing squad, a first in 65 years.",
    },
    {
        "place": "GAMBIA",
        "badge": None,
        "headline": "ELECTION DAY",
        "summary": "Voters decide whether President Barrow wins a third term.",
    },
    {
        "place": "AUSTRALIA",
        "badge": None,
        "headline": "40C HEATWAVE, FIRE ALERTS",
        "summary": "Extreme heat and fire warnings; the under-16 social media ban looms.",
    },
]


def load_font(size: int, style: str = "bold") -> ImageFont.FreeTypeFont:
    candidates = {
        "display": [
            ("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 0),
            ("/System/Library/Fonts/Avenir Next.ttc", 0),
            ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
            ("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 0),
        ],
        "bold": [
            ("/System/Library/Fonts/Avenir Next.ttc", 0),
            ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
            ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 0),
            ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 0),
        ],
        "demi": [
            ("/System/Library/Fonts/Avenir Next.ttc", 2),
            ("/System/Library/Fonts/HelveticaNeue.ttc", 1),
            ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 0),
            ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 0),
        ],
    }
    for path, idx in candidates.get(style, candidates["bold"]):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size, index=idx)
            except Exception:
                continue
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        bbox = draw.textbbox((0, 0), candidate, font=font)
        if bbox[2] - bbox[0] <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_world_map_dots(draw: ImageDraw.ImageDraw) -> None:
    rows = len(WORLD_GRID)
    cols = len(WORLD_GRID[0])
    x0, x1 = 32, W - 32
    y0, y1 = 155, H - 70
    step_x = (x1 - x0) / (cols - 1)
    step_y = (y1 - y0) / (rows - 1)
    for r, row in enumerate(WORLD_GRID):
        for c, cell in enumerate(row):
            cx = x0 + c * step_x
            cy = y0 + r * step_y
            if cell == "1":
                rad = 7
                draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=MAP_DOT)
            else:
                rad = 2
                draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(232, 224, 208))


def build_poster(out_path: Path) -> None:
    base = Image.new("RGBA", (W, H), BG + (255,))
    bg_draw = ImageDraw.Draw(base)

    # Dotted world-map backdrop
    draw_world_map_dots(bg_draw)

    # Top accent bar & masthead
    bg_draw.rectangle([0, 0, W, 12], fill=RED + (255,))

    f_title = load_font(48, "display")
    f_date = load_font(23, "bold")
    f_place = load_font(23, "bold")
    f_badge = load_font(18, "bold")
    f_head = load_font(29, "bold")
    f_summary = load_font(23, "demi")
    f_footer = load_font(22, "bold")

    # Header text
    bg_draw.text((38, 34), "THE WORLD TODAY", font=f_title, fill=INK + (255,))

    date_text = "SUNDAY 6 DECEMBER 2026"
    d_bbox = bg_draw.textbbox((0, 0), date_text, font=f_date)
    dw = d_bbox[2] - d_bbox[0]
    dh = d_bbox[3] - d_bbox[1]
    pill_pad_x, pill_pad_y = 14, 10
    px1 = W - 38
    px0 = px1 - dw - pill_pad_x * 2
    py0 = 40
    py1 = py0 + dh + pill_pad_y * 2 + 4
    bg_draw.rectangle([px0, py0, px1, py1], fill=RED + (255,))
    bg_draw.text((px0 + pill_pad_x, py0 + pill_pad_y - 2), date_text, font=f_date, fill=(255, 255, 255, 255))

    # Double editorial rule below header
    bg_draw.line([(36, 114), (W - 36, 114)], fill=INK + (255,), width=4)
    bg_draw.line([(36, 122), (W - 36, 122)], fill=INK + (255,), width=1)

    # Semi-transparent overlay for the 6 story panels
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ov_draw = ImageDraw.Draw(overlay)

    margin_x = 36
    gap_x = 24
    panel_w = (W - margin_x * 2 - gap_x) // 2  # 464
    top_y = 142
    bottom_y = 936
    gap_y = 20
    panel_h = (bottom_y - top_y - gap_y * 2) // 3  # 251

    for idx, story in enumerate(STORIES):
        col = idx % 2
        row = idx // 2
        x0 = margin_x + col * (panel_w + gap_x)
        y0 = top_y + row * (panel_h + gap_y)
        x1 = x0 + panel_w
        y1 = y0 + panel_h

        # Panel background & crisp dark ink border + red top accent strip
        ov_draw.rectangle([x0, y0, x1, y1], fill=PANEL_BG, outline=INK + (255,), width=2)
        ov_draw.rectangle([x0, y0, x1, y0 + 6], fill=RED + (255,))

        pad_x = 18
        cur_y = y0 + 18

        # Place label pill
        place = story["place"]
        p_bbox = ov_draw.textbbox((0, 0), place, font=f_place)
        pw = p_bbox[2] - p_bbox[0]
        ph = p_bbox[3] - p_bbox[1]
        ov_draw.rectangle([x0 + pad_x, cur_y, x0 + pad_x + pw + 20, cur_y + ph + 12], fill=INK + (255,))
        ov_draw.text((x0 + pad_x + 10, cur_y + 3), place, font=f_place, fill=(255, 255, 255, 255))

        # Unverified badge if present
        if story["badge"]:
            bx = x0 + pad_x + pw + 30
            b_bbox = ov_draw.textbbox((0, 0), story["badge"], font=f_badge)
            bw = b_bbox[2] - b_bbox[0]
            bh = b_bbox[3] - b_bbox[1]
            ov_draw.rectangle(
                [bx, cur_y + 2, bx + bw + 14, cur_y + bh + 12],
                fill=(255, 240, 240, 255),
                outline=RED + (255,),
                width=2,
            )
            ov_draw.text((bx + 7, cur_y + 4), story["badge"], font=f_badge, fill=RED + (255,))

        cur_y += ph + 24

        # Headline
        max_text_w = panel_w - pad_x * 2
        head_lines = wrap_text(ov_draw, story["headline"], f_head, max_text_w)
        for line in head_lines:
            ov_draw.text((x0 + pad_x, cur_y), line, font=f_head, fill=INK + (255,))
            l_bbox = ov_draw.textbbox((0, 0), line, font=f_head)
            cur_y += (l_bbox[3] - l_bbox[1]) + 8

        cur_y += 6

        # Summary line
        sum_lines = wrap_text(ov_draw, story["summary"], f_summary, max_text_w)
        for line in sum_lines:
            ov_draw.text((x0 + pad_x, cur_y), line, font=f_summary, fill=SUB_INK + (255,))
            l_bbox = ov_draw.textbbox((0, 0), line, font=f_summary)
            cur_y += (l_bbox[3] - l_bbox[1]) + 7

    composed = Image.alpha_composite(base, overlay).convert("RGB")
    final_draw = ImageDraw.Draw(composed)

    # Footer
    final_draw.line([(36, 952), (W - 36, 952)], fill=INK, width=2)
    footer_text = "Sources: AP - Reuters - AFP - BBC - 6 Dec 2026"
    f_bbox = final_draw.textbbox((0, 0), footer_text, font=f_footer)
    fw = f_bbox[2] - f_bbox[0]
    final_draw.text(((W - fw) // 2, 966), footer_text, font=f_footer, fill=INK)

    # Deterministic PNG save
    composed.save(out_path, format="PNG", optimize=True)


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parent
    build_poster(repo_root / "entry.png")
