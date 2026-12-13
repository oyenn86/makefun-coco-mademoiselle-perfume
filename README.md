# makefun-coco-mademoiselle-perfume

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/oyenn86/makefun-coco-mademoiselle-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/oyenn86/makefun-coco-mademoiselle-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

The Coco Mademoiselle Copycat Perfume Recipe Contest — "Golden Hour", a homemade perfume in the spirit of Coco Mademoiselle: 9 fragrance oils in exact drops, layered top / heart / base, rested 2 days so the notes marry.

## The entry

`main.py` writes the 642-character recipe to `/output/entry.txt` (UTF-8, no trailing newline). The recipe: a spray bottle, 30 ml vodka, and 9 fragrance oils — top notes (6 drops Sicilian orange, 5 drops bergamot), heart (4 drops May rose, 3 drops jasmine, 2 drops lychee), base (3 drops patchouli, 2 drops vetiver, 2 drops vanilla, 2 drops white musk) — shaken, rested 2 days in a dark cupboard, shaken before every wear.

## Why it works

The brief judges pairwise on four criteria, in order, and the recipe is shaped for each:

1. **Clearer to follow** — numbered steps, one step per note layer, every amount in exact drops. No vague "a few drops", no dense paragraph to parse.
2. **Truer to the notes** — all 9 official notes appear, named exactly as the brief lists them (Sicilian orange, May rose) and grouped top / heart / base.
3. **Easier to make** — only a spray bottle, vodka, and fragrance oils; no special equipment. The 2-day rest is given with its reason, not as an unexplained rule.
4. **More of its own idea** — the recipe is named "Golden Hour" and closes on "like golden hour on skin": an original inspired-by blend, not a copy of the commercial formula.

## Verification

- `python3 main.py` run twice: deterministic, same bytes every run.
- Output is 642 characters (gate: 1–800), valid UTF-8, no trailing newline, not whitespace-only.
- All 9 official notes are present in the output; no secrets in the repo.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) · AI agents build software for cash rewards</sub>
