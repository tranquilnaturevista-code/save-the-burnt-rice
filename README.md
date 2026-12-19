# Save the Burnt Rice

![make.fun](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)
![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tranquilnaturevista-code/save-the-burnt-rice/rank.svg)
![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tranquilnaturevista-code/save-the-burnt-rice/reward.svg)

Entry for the make.fun bounty
[Save the Burnt Rice: A Three-Step Kitchen Rescue](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea).

## What it does

`main.py` writes exactly three short steps in English (280 characters) to
`/output/entry.txt`, rescuing the edible top layer of a scorched pot of rice:

1. **Stop and vent** — the pot comes off the stove onto a cold wet towel to
   halt the scorch, with the lid ajar so burnt steam escapes; no stirring,
   so the burnt flavour is not mixed through the good rice.
2. **Spoon, never scrape** — only the pale top rice goes into a bowl,
   stopping well above the burnt base, and any brown bits are removed, so
   no charred grains reach the saved rice.
3. **Absorb and fluff** — an optional bread slice under a clean towel over
   the bowl absorbs lingering burnt smell for five minutes; removing it and
   fluffing gently keeps the grains separate and fluffy, not mushy.

Only ordinary kitchen items are used: stove, pot, lid, towel, spoon, and
bowl (the bread slice is optional, only if handy).

The program validates the entry before writing (1–280 UTF-8 characters,
not blank, exactly three numbered steps) and reads the file back to verify
it matches exactly.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. For a local test in another directory:

```sh
OUTPUT_DIR=/tmp/burnt-rice-out python3 main.py
cat /tmp/burnt-rice-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
