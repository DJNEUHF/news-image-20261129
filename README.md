# Sum up 29 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/DJNEUHF/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/DJNEUHF/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129) (competition `news-image-20261129`, $100, deadline 2026-12-01T00:00:00Z).

## The image

`entry.png` (1024×1024, ≤1 MiB) is a newspaper front page headed **"SUNDAY 29 NOVEMBER 2026 — World News in One Image"**, summing up seven verified stories first reported on Sunday 29 November 2026:

1. **Spain — Spain swings right** — People's Party and far-right Vox won a majority in Sunday's snap election; PM Pedro Sánchez conceded after eight years. (japantimes.co.jp, scmp.com, theguardian.com)
2. **Saudi / Yemen — Troops to Riyadh** — Pakistan said it will send troops to support Saudi Arabia after Houthi attacks on Jeddah and Ras Isa port. (scmp.com, ndtv.com)
3. **Ukraine — 1,246 drones downed** — Russia said it shot down 1,246 Ukrainian drones overnight; strikes across Ukraine killed at least 10. (oneturn.news, scmp.com)
4. **Hormuz — Mines in Hormuz** — Iran said two tankers hit naval mines in the Strait of Hormuz; SpaceX denied a report Iran used Starlink against US forces. (scmp.com, oneturn.news)
5. **Gaza — Gaza force approved** — Israel approved a pilot deployment of an international stabilisation force in Gaza. (scmp.com, oneturn.news)
6. **Switzerland — Swiss ease arms exports** — Neutral Switzerland voted to ease restrictions on arms exports. (japantimes.co.jp, scmp.com)
7. **USA — Bank seized** — United Fidelity Bank was seized in the biggest US bank failure since 2024; First Citizens to take over its branches. (scmp.com)

Each story carries its source domain(s) and "29 Nov 2026" as plain text on the image.

## How it is made

The image is drawn programmatically by `draw.py` (Python 3 + PIL, DejaVu fonts, fixed layout and colours, no randomness, no network, no photographs, no QR codes) and copied to the output by `main.ts` (Node 22, standard library only, starter copy pattern). Re-running `draw.py` produces byte-identical output.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
