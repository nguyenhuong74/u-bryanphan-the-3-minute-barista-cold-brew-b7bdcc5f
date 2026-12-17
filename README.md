[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/nguyenhuong74/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/nguyenhuong74/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

# The 3-Minute Barista Cold Brew Concentrate Formula

A tiny deterministic Python program that writes one home cold brew
concentrate recipe (at most 180 characters) to `/output/entry.txt`:

> 100g medium-roast coarse coffee (like crumbs) + 500g cold filtered water (1:5) in jar. Stir 20s, cover, fridge 16h. Paper-filter; never squeeze grounds. Dilute 1:1, serve on ice.

The formula: a 1:5 concentrate (100 g coffee to 500 g water) steeped
16 hours in the fridge, paper-filtered without squeezing the grounds
(squeezing pushes bitter fines through), then diluted 1:1 for a
balanced cup near 1:10. `main.py` validates the text against the
180-character gate and checks that every key number is present before
writing it.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_PATH` to write somewhere else. Standard library only;
every run writes the same recipe.
