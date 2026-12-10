# Donut Duel: Recipes Go Head to Head

[![Competition](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![Rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/m1651/makefun-donut-duel-recipes/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/m1651/makefun-donut-duel-recipes/reward.svg)](https://make.fun/leaderboard)

Entry for the make.fun bounty **Donut Duel: Recipes Go Head to Head** — a program that writes one donut recipe to `/output/entry.txt`.

The recipe is a brown-butter brioche donut with a vanilla glaze: exact ingredient amounts, a step-by-step method with proofing times and frying temperature, and a precisely measured glaze, written so a beginner can cook from it.

## How to run

```sh
python3 main.py
```

This creates `/output` if needed and writes the recipe to `/output/entry.txt` (UTF-8, under 1000 characters).

## Files

- `main.py` — the entry program (stdlib only, no network)
- `LICENSE` — MIT License
