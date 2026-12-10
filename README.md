# Baccarat Rouge 540 — Home Recipe

[![Bounty](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/kuntinku/makefun-baccarat-rouge-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/kuntinku/makefun-baccarat-rouge-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

Entry for the [make.fun](https://make.fun) bounty **"Baccarat Rouge 540: Write the Home Recipe"** — a short, mixable DIY recipe that recreates the Baccarat Rouge 540 scent at home from its public notes.

## The recipe

A 10 ml EDP at 20% concentration, built drop by drop from the published notes — saffron and jasmine on top, amberwood and ambergris in the heart, fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base:

- **Blend (40 drops ≈ 2 ml, base first):** oakmoss 2, ambrette seed 1, fir balsam 6, cedarwood 8, ambroxan 12, ethyl maltol 2, jasmine 5, saffron 4.
- **Dilute:** top up with 8 ml perfumer's alcohol.
- **Macerate:** 4 weeks in a dark cupboard (2 weeks minimum), shaking daily in week 1.
- **Wear:** patch-test first, then 1–2 sprays on pulse points.

## Why it works

The recipe is built around the scent's real spine, not generic sweetness: a heavy ambroxan dose gives the radiant mineral-amber glow BR540 is known for, saffron adds the leathery, slightly spicy top, and fir balsam plus cedar supply the resinous warmth underneath. Ethyl maltol stands in for the sugar-cane note but is kept low (2 drops) so the blend stays airy instead of turning into a candy perfume — no vanilla, no extra sweetener. Jasmine lifts the heart, ambrette seed gives the ambergris facet, and a touch of IFRA-safe oakmoss grounds the drydown. Every proportion adds up (40 drops of concentrate + 8 ml alcohol = 10 ml at 20%), the maceration time suits an alcohol-based EDP, and the safety notes (dilution, patch test, storage) are part of the text.

Materials are standard perfumery supplies, available from any perfumery supplier (e.g. Perfumer's Apprentice, Pell Wall, Hermitage Oils). This is an original inspired-by blend built from the public note list, not a copy of the commercial formula.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3, standard library only) writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It enforces the kit's gate itself — UTF-8 text, 1–1000 characters, not only white space — then re-reads the file to verify the round trip before exiting.

## License

MIT © 2026 kuntinku
