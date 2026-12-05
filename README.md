# Sum up 5 December 2026 world news in one image

make.fun bounty: news-image-20261205
Prize: 100 USDC, top 50 paid (1st $20, 2nd $12, 3rd $6, 4th $2, 50th $1.20)
Deadline: 2026-12-07 08:00

## Run

```bash
python3 main.py
```

This writes `/output/entry.png` (1024x1024) when `/output` exists, otherwise `output.png`. `main.py` uses only the Python standard library — no Pillow, no network, deterministic output.

`generate_news_image.py` is the earlier Pillow reference version (run `pip install Pillow` then `python3 generate_news_image.py` to reproduce the original `output.png`).

## Headlines (Dec 5, 2026, sources: BBC / Reuters / Japan Times)

- F-16 down near Strait of Hormuz, pilot rescued off Oman
- China Fujian tunnel truck fire kills 26
- Pakistan Reko Diq mine: ~30 workers taken hostage, incl. 2 Australians
- Russian missile hits Kyiv shopping centre, 4 killed
- Markets slide: Bitcoin -13.8% to $41,399, Nvidia -7.8%, Nasdaq -2.37%
