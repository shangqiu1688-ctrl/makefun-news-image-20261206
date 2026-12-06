#!/usr/bin/env python3
"""make.fun bounty: Sum up 6 December's world news in one image.
Runs offline, writes /output/entry.png (1024x1024, deterministic).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (10, 14, 26)
PANEL = (18, 26, 46)
ACCENT = (255, 176, 32)
WHITE = (235, 240, 250)
MUTED = (150, 165, 195)
RED = (255, 92, 92)
CYAN = (80, 200, 255)
GREEN = (90, 220, 150)
ORANGE = (255, 140, 60)

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for p in (f"/usr/share/fonts/truetype/dejavu/{name}", name):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()

def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    s = W / 1200.0  # scale from the 1200px design
    def X(v): return int(v * s)
    for gx in range(40, 1160, 28):
        for gy in range(150, 980, 28):
            d.ellipse([X(gx), X(gy), X(gx) + 3, X(gy) + 3], fill=(35, 48, 78))
    d.rectangle([0, 0, W, X(120)], fill=PANEL)
    d.text((X(50), X(24)), "6 DEC 2026", font=font(X(52), True), fill=ACCENT)
    d.text((X(50), X(84)), "THE WORLD IN ONE FRAME", font=font(X(24)), fill=MUTED)
    d.text((X(880), X(38)), "SUNDAY", font=font(X(34), True), fill=WHITE)
    nodes = [
        (180, 300, RED,    "PAKISTAN", "Mine attack", "hostages taken"),
        (600, 260, ORANGE, "HORMUZ", "Tankers ablaze*", "jet down, pilot safe"),
        (980, 320, CYAN,   "UKRAINE", "Strikes & dam hit", "nuclear plant re-gridded"),
        (220, 620, WHITE,  "USA", "First military", "execution since 1961"),
        (620, 600, GREEN,  "GAMBIA", "Election day", "a third term at stake"),
        (980, 640, ACCENT, "AUSTRALIA", "40C+ heatwave", "fire warnings, teen ban"),
    ]
    pts = [(X(x), X(y)) for x, y, *_ in nodes]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        d.line([x1, y1, x2, y2], fill=(60, 75, 115), width=2)
    for (x, y, c, kicker, l1, l2), (px, py) in zip(nodes, pts):
        d.ellipse([px - X(46), py - X(46), px + X(46), py + X(46)], outline=c, width=4)
        d.ellipse([px - X(10), py - X(10), px + X(10), py + X(10)], fill=c)
        tx = X(x - 90) if x < 900 else X(x - 170)
        d.text((tx, py + X(62)), kicker, font=font(X(26), True), fill=c)
        d.text((tx, py + X(98)), l1, font=font(X(25)), fill=WHITE)
        d.text((tx, py + X(130)), l2, font=font(X(25)), fill=MUTED)
    d.rectangle([0, H - X(130), W, H], fill=PANEL)
    d.text((X(50), H - X(105)), "* Iran says - unverified. Sources: AP / Reuters / AFP / BBC wires, 6 Dec 2026.", font=font(X(21)), fill=MUTED)
    d.text((X(50), H - X(60)), "One planet. Six fires to watch.", font=font(X(28), True), fill=WHITE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), optimize=False)

if __name__ == "__main__":
    main()
