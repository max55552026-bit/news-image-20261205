#!/usr/bin/env python3
"""
Sum up 5 December 2026 world news in one image.
make.fun bounty: news-image-20261205, 100 USDC, top 50 paid.
Generates output.png (1024x1024) from the verified headlines below.
Sources: BBC / Reuters / Japan Times, Dec 5, 2026.
Run: python3 generate_news_image.py
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
img = Image.new('RGB', (W, H), (10, 16, 32))
d = ImageDraw.Draw(img)

try:
    f_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
    f_head = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 32)
    f_body = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
    f_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
except Exception:
    f_title = f_head = f_body = f_small = ImageFont.load_default()

d.rectangle([0, 0, W, 150], fill=(255, 180, 0))
d.text((40, 35), "DEC 5, 2026", font=f_title, fill=(10, 16, 32))
d.text((40, 100), "World News in One Image", font=f_small, fill=(10, 16, 32))

items = [
    ("F-16 DOWN, PILOT RESCUED", "US jet crashes near Strait of Hormuz; pilot rescued off Oman."),
    ("CHINA TUNNEL FIRE: 26 DEAD", "Truck fire in a Fujian highway tunnel kills 26 people."),
    ("PAKISTAN MINE HOSTAGES", "Militants seize ~30 workers at Reko Diq, incl. 2 Australians."),
    ("KYIV HIT, 4 KILLED", "Russian missile strikes Kyiv shopping centre; EU calls it a possible war crime."),
    ("MARKETS SLIDE", "Bitcoin -13.8% to $41,399. Nvidia -7.8%. Nasdaq -2.37%."),
]

y = 180
for head, body in items:
    d.rectangle([40, y, W-40, y+130], outline=(255, 180, 0), width=3)
    d.text((60, y+12), head, font=f_head, fill=(255, 255, 255))
    for i, line in enumerate(textwrap.wrap(body, width=48)):
        d.text((60, y+55+i*32), line, font=f_body, fill=(200, 210, 230))
    y += 150

d.text((40, 960), "Sources: BBC / Reuters / Japan Times, Dec 5, 2026", font=f_small, fill=(150, 160, 180))
img.save('output.png')
print("Saved output.png (1024x1024)")
