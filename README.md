# Breaking: World News 5 Dec 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/karwizinudin/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/karwizinudin/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty
[news-image-20261205](https://make.fun/bounty/news-image-20261205):
the world news of Saturday 5 December 2026 in one image, styled as a
breaking-news TV frame.

- **Lead story:** China's Tianwen-2 collected the first samples from
  the tiny near-Earth asteroid 2016 HO3 (03:59 UTC), making China the
  third country to sample an asteroid after Japan and the US. The
  return capsule is due in late 2027.
- **Ticker:** Ukraine 12 killed in Russian strikes; Fujian tunnel
  fire 26 dead; Papua unrest toll 64 dead; Hadjar takes his first F1
  pole in Abu Dhabi; a Houthi missile toward Riyadh was intercepted.

Sources: CNSA/Xinhua reports, Reuters, Polri via Indonesian media,
Chinese state media.

## How it works

`render.py` (Pillow) draws the 1024×1024 artwork and writes
`entry.png`. `main.py` is standard-library only: it copies the
shipped `entry.png` to `/output/entry.png`, so the entry runs in a
bare Python image with no PIL or fonts installed.

## License

MIT — see [LICENSE](LICENSE).
