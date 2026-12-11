"""Home amber-wood perfume recipe, four lines for the judges.

Ratios, maceration, dilution and wearing notes, in that order.
"""

from pathlib import Path

LINES = [
    "Inspired-by home version (original, not the commercial formula). "
    "Makes 50 ml at about 18% strength.",
    "Concentrate (9 ml): saffron accord 0.8 ml, jasmine sambac absolute 10% 1.2 ml, "
    "hedione 2.0 ml, ambroxan 10% 2.5 ml, cedarwood Atlas 1.0 ml, fir balsam 0.7 ml, "
    "ethyl maltol 10% 0.8 ml.",
    "Method: blend concentrate in a clean amber bottle, rest 48 hours, then add "
    "perfumer's alcohol to 50 ml. Macerate 3-4 weeks in the dark, shaking gently "
    "every few days; chill overnight and coffee-filter if cloudy.",
    "Wear: 2 sprays maximum — one chest, one wrist, do not rub. Expect airy "
    "saffron-jasmine first, then warm amber-wood. Patch-test first; keep away "
    "from flame and eyes.",
]


def recipe_text() -> str:
    return "\n".join(LINES)


def run() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(recipe_text(), encoding="utf-8")


if __name__ == "__main__":
    run()
