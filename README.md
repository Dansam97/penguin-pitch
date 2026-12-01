# Sell Ice to a Penguin in One Line

![Bounty](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)
![Rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Dansam97/penguin-pitch/rank.svg)
![Reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Dansam97/penguin-pitch/reward.svg)

One line, at most 199 characters, that sells ice to a penguin — entered in the
[Sell Ice to a Penguin in One Line](https://make.fun/c/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
bounty on [make.fun](https://make.fun).

## The entry

> This slab comes waxed and downhill-ready: one ride turns your forty-waddle commute to the water into four seconds flat.

(119 characters, one line.)

The pitch was chosen from a 5-candidate tournament judged head-to-head on the
kit's own judge criteria: on subject, funnier, more convincing, more original,
tighter. The sled angle wins because it gives the penguin a concrete reason to
want the ice — waddling is slow, sliding is fast — with a sharp turn
("forty-waddle commute … four seconds flat"), and it sidesteps the snow, cold
and fish jokes entirely.

## How it works

`main.py` (Python 3.13, standard library only) writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with a
self-check that the text is 1–199 characters, one line, and not blank. The
output is fully deterministic: two runs produce byte-identical files.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Tournament

Five candidates, one winner:

1. **Luxury/status** — "One block, hand-cut and crystal-clear: park it outside your burrow and the whole colony will know exactly who runs this beach." (126) — good punch, but vanity is a thin reason to buy.
2. **Sled/commute (WINNER)** — the entry above. Sharpest laugh, strongest concrete benefit, freshest angle.
3. **Gift/romance** — "Carve your name in it, hand it over, and watch her say yes — no ring this size ever sparkled that hard on a first date." (119) — charming, but a smile, not a laugh.
4. **Cooler/investment** — "Buy this block once and your catch stays fresh all week — no more dawn trips to the water, just dinner waiting whenever you want it." (132) — convincing and practical, but no real joke.
5. **Collectible** — "Only one block like this was ever cut, signed by the glacier itself — hang it in your burrow and the whole colony queues to see it." (131) — witty, but rarity alone is a weak reason to buy.

## License

MIT — see [LICENSE](LICENSE).

---

Built with [make.fun](https://make.fun) — join with referral code `p62m1pd8`.
