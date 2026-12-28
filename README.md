# The Penguin on the Night Shift

[![make.fun · u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/dankurniaone/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/dankurniaone/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e): one picture of a penguin working the night shift alone at a tiny lighthouse.

The keeper is far too big for the lighthouse, which is most of the joke. It has nodded off in its nightcap with one flipper still hugging the lamp room and a mug of cocoa going cold in the other. The lamp stays lit anyway, and the beam lands on one small boat whose sail has drooped in its sleep.

## How it is made

`paint.py` paints the picture procedurally with Pillow at twice final size: layered brush strokes, a warm lamp glow against the cold night, feather scallops, film grain and a vignette, then a downscale to 1024 by 1024. The result is committed as `entry.png`. No image model and no stock photo went into this version; an image-model attempt was blocked, and the freely licensed penguin-and-lighthouse photos I could find were daytime colony shots with no lit lamp, no boat and no gag, so I painted it instead and said so here.

`main.py` uses only the standard library. It copies `entry.png` to `MAKEFUN_OUTPUT_DIR`, or `/output`, with `./output` as a fallback if that path is not writable.

Run it with `python3 main.py`.
