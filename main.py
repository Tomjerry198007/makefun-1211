"""A steadying letter after a first crypto mistake.

One honest lesson, no lecture, coffee at the end.
"""

from pathlib import Path

GREETING = "Dear friend,"
BODY_PARTS = (
    "I know that sick, quiet feeling after the first bad trade, so hear this from "
    "someone who paid the same tuition: the market did not steal your money, it sold "
    "you a lesson at full price. ",
    "Mine was simple — never risk rent money on a coin I could not explain to my "
    "mother in one sentence. ",
    "Write your rule down tonight, while it still stings, and keep the amount small "
    "enough that a loss teaches instead of wounds. ",
    "You are not behind; you are just early, and early people who survive get to stay. ",
    "I'm proud you told me instead of hiding it. Coffee is on me, charts stay closed.",
)


def letter_text() -> str:
    return GREETING + "\n" + "".join(BODY_PARTS)


def run() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(letter_text(), encoding="utf-8")


if __name__ == "__main__":
    run()
