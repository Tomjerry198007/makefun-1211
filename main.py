"""The cat collected rent in chin scratches; that is the whole entry.

Kept under the tighter character cap of this contest.
"""

from pathlib import Path

SETUP = "Sorry I'm late; my cat sat on my keys, looked me dead in the eye, "
PAYOFF = "and charged one minute of chin scratches as rent."


def cat_excuse() -> str:
    return SETUP + PAYOFF


def run() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(cat_excuse(), encoding="utf-8")


if __name__ == "__main__":
    run()
