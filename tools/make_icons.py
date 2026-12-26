# -*- coding: utf-8 -*-
"""Copy the existing favicon set (logo unchanged per instruction) and
build the og-card share image with the original gold logo."""
import math
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.normpath(os.path.join(HERE, "..", "site", "img"))
THEME_IMG = r"C:\httpswww.adamsonbrothers.com\adamson-brothers\assets\img"

FAVICONS = ["favicon.svg", "favicon.ico", "favicon-32.png", "favicon-48.png",
            "favicon-192.png", "favicon-512.png", "apple-touch-icon.png"]


def main():
    for name in FAVICONS:
        shutil.copyfile(os.path.join(THEME_IMG, name), os.path.join(IMG, name))

    # og-card 1200x630: deep navy + soft radial glows + original gold logo
    W, H = 1200, 630
    base = (0x1C, 0x1E, 0x54)
    card = Image.new("RGB", (W, H), base)
    gp = card.load()
    blobs = [((180, 80), 520, (0x53, 0x3A, 0xFD), 0.55),
             ((1050, 560), 460, (0xEA, 0x22, 0x61), 0.4),
             ((700, 120), 360, (0xF5, 0xB9, 0x42), 0.25)]
    for y in range(H):
        for x in range(0, W, 3):
            r, g, b = base
            for (cx, cy), rad, col, amp in blobs:
                dist = math.hypot(x - cx, y - cy)
                if dist < rad:
                    t = amp * (1 - dist / rad) ** 2
                    r += int((col[0] - base[0]) * t)
                    g += int((col[1] - base[1]) * t)
                    b += int((col[2] - base[2]) * t)
            c = (min(r, 255), min(g, 255), min(b, 255))
            for dx in range(3):
                if x + dx < W:
                    gp[x + dx, y] = c

    logo = Image.open(os.path.join(THEME_IMG, "adamson-brothers-logo.png")).convert("RGBA")
    lw = 300
    lh = int(logo.height * lw / logo.width)
    logo = logo.resize((lw, lh), Image.LANCZOS)
    card.paste(logo, (80, 120), logo)

    def font(size, light=True):
        names = ["segoeuil.ttf", "segoeui.ttf", "arial.ttf"] if light else ["segoeui.ttf", "arial.ttf"]
        for name in names:
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                continue
        return ImageFont.load_default()

    d = ImageDraw.Draw(card)
    d.text((80, 330), "Adamson Brothers Corp.", font=font(72), fill=(255, 255, 255))
    d.text((84, 430), "Exchange Listing Advisory  ·  NYSE & NASDAQ", font=font(36), fill=(0xC3, 0xC8, 0xF2))
    d.text((84, 498), "Est. 1998  ·  adamsonbrothers.com", font=font(28), fill=(0x9EA, 0x93, 0xC9)[0:3] if False else (0x8E, 0x93, 0xC9))
    card.save(os.path.join(IMG, "og-card.png"))
    print("favicons copied, og-card written")


if __name__ == "__main__":
    main()
