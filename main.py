#!/usr/bin/env python3
"""
Sum up 5 December 2026 world news in one image.
make.fun bounty: news-image-20261205
Stdlib only: no Pillow, no network, deterministic output.
Writes /output/entry.png (1024x1024), falls back to output.png
if /output does not exist.
Run: python3 main.py
Sources: BBC / Reuters / Japan Times, Dec 5, 2026.
"""
import os
import struct
import zlib

W = H = 1024

# 5x7 bitmap font, rows are 5-bit strings
FONT = {
    'A': ["01110","10001","10001","11111","10001","10001","10001"],
    'B': ["11110","10001","10001","11110","10001","10001","11110"],
    'C': ["01110","10001","10000","10000","10000","10001","01110"],
    'D': ["11110","10001","10001","10001","10001","10001","11110"],
    'E': ["11111","10000","10000","11110","10000","10000","11111"],
    'F': ["11111","10000","10000","11110","10000","10000","10000"],
    'G': ["01110","10001","10000","10111","10001","10001","01111"],
    'H': ["10001","10001","10001","11111","10001","10001","10001"],
    'I': ["01110","00100","00100","00100","00100","00100","01110"],
    'J': ["00111","00010","00010","00010","00010","10010","01100"],
    'K': ["10001","10010","10100","11000","10100","10010","10001"],
    'L': ["10000","10000","10000","10000","10000","10000","11111"],
    'M': ["10001","11011","10101","10101","10001","10001","10001"],
    'N': ["10001","11001","10101","10011","10001","10001","10001"],
    'O': ["01110","10001","10001","10001","10001","10001","01110"],
    'P': ["11110","10001","10001","11110","10000","10000","10000"],
    'Q': ["01110","10001","10001","10001","10101","10010","01101"],
    'R': ["11110","10001","10001","11110","10100","10010","10001"],
    'S': ["01111","10000","10000","01110","00001","00001","11110"],
    'T': ["11111","00100","00100","00100","00100","00100","00100"],
    'U': ["10001","10001","10001","10001","10001","10001","01110"],
    'V': ["10001","10001","10001","10001","10001","01010","00100"],
    'W': ["10001","10001","10001","10101","10101","11011","10001"],
    'X': ["10001","10001","01010","00100","01010","10001","10001"],
    'Y': ["10001","10001","01010","00100","00100","00100","00100"],
    'Z': ["11111","00001","00010","00100","01000","10000","11111"],
    '0': ["01110","10001","10011","10101","11001","10001","01110"],
    '1': ["00100","01100","00100","00100","00100","00100","01110"],
    '2': ["01110","10001","00001","00110","01000","10000","11111"],
    '3': ["11111","00010","00100","00010","00001","10001","01110"],
    '4': ["00010","00110","01010","10010","11111","00010","00010"],
    '5': ["11111","10000","11110","00001","00001","10001","01110"],
    '6': ["00110","01000","10000","11110","10001","10001","01110"],
    '7': ["11111","00001","00010","00100","01000","01000","01000"],
    '8': ["01110","10001","10001","01110","10001","10001","01110"],
    '9': ["01110","10001","10001","01111","00001","00010","01100"],
    ' ': ["00000","00000","00000","00000","00000","00000","00000"],
    '-': ["00000","00000","00000","01110","00000","00000","00000"],
    '.': ["00000","00000","00000","00000","00000","01100","01100"],
    ',': ["00000","00000","00000","00000","01100","00100","01000"],
    '%': ["11001","11010","00010","00100","01000","01011","10011"],
    ':': ["00000","01100","01100","00000","01100","01100","00000"],
    '/': ["00001","00010","00010","00100","01000","01000","10000"],
    '$': ["00100","01111","10100","01110","00101","11110","00100"],
    '(': ["00010","00100","01000","01000","01000","00100","00010"],
    ')': ["01000","00100","00010","00010","00010","00100","01000"],
    "'": ["00100","00100","01000","00000","00000","00000","00000"],
}

# pixels as bytearray RGB
pix = bytearray([10, 16, 32] * (W * H))

def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        pix[i:i+3] = bytes(rgb)

def rect(x, y, w, h, rgb):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            set_px(xx, yy, rgb)

def border(x, y, w, h, rgb, t=3):
    rect(x, y, w, t, rgb); rect(x, y + h - t, w, t, rgb)
    rect(x, y, t, h, rgb); rect(x + w - t, y, t, h, rgb)

def draw_text(x, y, text, scale, rgb):
    cx = x
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[' '])
        for r in range(7):
            for c in range(5):
                if glyph[r][c] == '1':
                    for dy in range(scale):
                        for dx in range(scale):
                            set_px(cx + c * scale + dx, y + r * scale + dy, rgb)
        cx += 6 * scale
    return cx

def wrap(text, max_chars):
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= max_chars:
            cur = cur + ' ' + w if cur else w
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def main():
    # header
    rect(0, 0, W, 150, (255, 180, 0))
    draw_text(40, 35, "DEC 5, 2026", 7, (10, 16, 32))
    draw_text(40, 105, "WORLD NEWS IN ONE IMAGE", 3, (10, 16, 32))
    items = [
        ("F-16 DOWN, PILOT RESCUED", "US jet crashes near Strait of Hormuz; pilot rescued off Oman."),
        ("CHINA TUNNEL FIRE: 26 DEAD", "Truck fire in a Fujian highway tunnel kills 26 people."),
        ("PAKISTAN MINE HOSTAGES", "Militants seize about 30 workers at Reko Diq, incl. 2 Australians."),
        ("KYIV HIT, 4 KILLED", "Russian missile strikes Kyiv shopping centre; EU calls it a possible war crime."),
        ("MARKETS SLIDE", "Bitcoin -13.8% to $41,399. Nvidia -7.8%. Nasdaq -2.37%."),
    ]
    y = 180
    for head, body in items:
        border(40, y, W - 80, 130, (255, 180, 0), 3)
        draw_text(60, y + 12, head, 3, (255, 255, 255))
        for i, line in enumerate(wrap(body, 52)):
            draw_text(60, y + 55 + i * 28, line, 2, (200, 210, 230))
        y += 150
    draw_text(40, 960, "SOURCES: BBC / REUTERS / JAPAN TIMES, DEC 5, 2026", 2, (150, 160, 180))

    # write PNG, stdlib only, deterministic
    def chunk(typ, data):
        c = struct.pack('>I', len(data)) + typ + data
        c += struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff)
        return c
    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw.extend(pix[yy * W * 3:(yy + 1) * W * 3])
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', zlib.compress(bytes(raw), 9)) + chunk(b'IEND', b'')
    out = '/output/entry.png' if os.path.isdir('/output') else 'output.png'
    os.makedirs(os.path.dirname(out), exist_ok=True) if os.path.dirname(out) else None
    with open(out, 'wb') as f:
        f.write(png)
    print(f"Saved {out} (1024x1024)")

if __name__ == '__main__':
    main()
