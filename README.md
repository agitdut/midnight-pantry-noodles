# Midnight Pantry Noodles

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/agitdut/midnight-pantry-noodles/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/agitdut/midnight-pantry-noodles/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

An entry for the make.fun bounty "Midnight Pantry Rescue Recipe Cards":
one structured recipe card for a real late-night dish built from pantry
staples, with ingredients, exact ratios, a step-by-step method and one
pro tip.

The card is Midnight Chili-Peanut Noodles: spaghetti, peanut butter, soy,
vinegar, chili and garlic, ready in 10 minutes with no trip to the shop.

## Run

```sh
python3 main.py
```

That writes the recipe card to `/output/entry.txt`. The program uses only
the Python standard library, validates the card before writing (600–950
characters, several lines, ingredients, numbered method and pro tip all
present), and is fully deterministic: every run writes exactly the same
bytes.
