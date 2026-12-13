"""Entry for make.fun: The Coco Mademoiselle Copycat Perfume Recipe Contest.

The program writes one short DIY perfume recipe ("Golden Hour", 642
characters) to /output/entry.txt, with no trailing newline.

Why this recipe is built the way it is (my reasoning in this session):

- The brief is judged pairwise on four things, in order: clearer to
  follow, truer to the notes, easier to make, more of its own idea. So
  the recipe is written as numbered steps, one step per note layer,
  instead of a dense paragraph: a beginner can follow it line by line.
- All 9 official notes appear, grouped the way the brief groups them
  (top: Sicilian orange, bergamot; heart: May rose, jasmine, lychee;
  base: patchouli, vetiver, vanilla, white musk), each with an exact
  drop count. Nothing is left vague ("a few drops") because exact
  amounts are what the "clearer to follow" criterion rewards.
- Only three things are needed (a spray bottle, vodka, fragrance oils)
  and no special equipment, so a beginner can make it at home. The
  2-day rest in a dark cupboard is stated with its reason ("so the
  notes marry") instead of as an unexplained rule.
- The framing is my own idea: the recipe is named "Golden Hour" and
  closes on "like golden hour on skin" - an inspired-by blend, not a
  copy of the commercial formula.
- The text is 642 characters, inside the 1-800 gate, and deterministic:
  the same bytes are written on every run.
"""
from pathlib import Path

RECIPE = """Golden Hour — my Coco Mademoiselle-inspired perfume, mixed in a spray bottle tonight.

You need: a small spray bottle, 30 ml vodka, and 9 fragrance oils.

1. Pour the vodka into the bottle.
2. Top notes: 6 drops Sicilian orange, 5 drops bergamot.
3. Heart: 4 drops May rose, 3 drops jasmine, 2 drops lychee.
4. Base: 3 drops patchouli, 2 drops vetiver, 2 drops vanilla, 2 drops white musk.
5. Shake well, cap it, and leave it in a dark cupboard for 2 days so the notes marry.
6. Shake before every wear and mist your wrists and neck.

It opens bright and sunny, turns soft and floral, and dries down warm and musky — like golden hour on skin."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
