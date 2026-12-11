"""Rice-cooker shoe excuse, printed for the late-arrival contest.

The toddler, the shoe and the breakfast all stay in one sentence.
"""

from pathlib import Path

OPENING = "Sorry I'm late — my toddler hid one shoe in the rice cooker, "
ENDING = "and I only found it when breakfast started smelling like a sneaker."


def excuse_line() -> str:
    return OPENING + ENDING


def run() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse_line(), encoding="utf-8")


if __name__ == "__main__":
    run()
