"""One percent battery, one small monk, one line of text.

Maps, photos and pride are released before the charger icon appears.
"""

from pathlib import Path

FIRST_HALF = "At 1% my phone becomes a monk: it lets go of maps, photos and pride, "
SECOND_HALF = "and spends its last breath showing me the charger icon."


def monk_line() -> str:
    return FIRST_HALF + SECOND_HALF


def run() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(monk_line(), encoding="utf-8")


if __name__ == "__main__":
    run()
