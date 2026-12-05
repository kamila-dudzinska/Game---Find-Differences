# -*- coding: utf-8 -*-
"""
Created on Sun Jul 12 17:22:28 2026
Updated on Fri Nov 20 2026 (one script for all 3 levels)

@author: Kamila Dudzińska

Supporting module with grid for an image.
It draws a grid with x/y coordinates on each level picture, so it is easy
to read the position of a difference and write it as para(x, y) in diff_old.py.

Library: pillow

Pillow - library used for opening, manipulating and saving image file formats.
Allows resizing, cropping and adding geometric shapes onto graphic.

"""

import os
from PIL import Image, ImageDraw, ImageFont

# paths are counted from the folder of this file, so it works from any working directory
katalog = os.path.dirname(os.path.abspath(__file__))
PICTURES = ["dif.png", "china.jpg", "paraguay_940.png"]     # level 1, 2, 3 - the same files as in the game
out_folder = os.path.join(katalog, "grids")
STEP = 50                     # odstęp siatki w pikselach

os.makedirs(out_folder, exist_ok=True)

# font
try:
    font = ImageFont.truetype("arial.ttf", 16)
except OSError:
    font = ImageFont.load_default()

for picture in PICTURES:
    # opening
    img = Image.open(os.path.join(katalog, "images", picture)).convert("RGBA")
    w, h = img.size

    # new transparent overlay - the grid is drawn on it, then put on the picture
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # vertical lines and description
    for x in range(0, w + 1, STEP):
        draw.line([(x, 0), (x, h)], fill=(255, 255, 255, 160), width=1)
        draw.text((x + 2, 2), f"x={x}", fill=(255, 255, 255, 220), font=font)

    # horizontal lines and description
    for y in range(0, h + 1, STEP):
        draw.line([(0, y), (w, y)], fill=(255, 255, 255, 160), width=1)
        draw.text((2, y + 2), f"y={y}", fill=(255, 255, 255, 220), font=font)

    # save image
    result = Image.alpha_composite(img, overlay)
    out_path = os.path.join(out_folder, "grid_" + os.path.splitext(picture)[0] + ".png")
    result.save(out_path)
    print("Zapisano plik:", out_path)
