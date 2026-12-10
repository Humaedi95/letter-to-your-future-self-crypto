"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter from the writer to their own future self
about a single crypto lesson, to /output/entry.txt.
"""

import os

LETTER = (
    "Dear future me,\n\n"
    "Remember the night you sold at 2 a.m.? The chart had bled all evening, "
    "your thumb hovered over the button, and you tapped sell just to make the fear stop. "
    "By morning the price had bounced back, and the forty dollars stayed lost.\n\n"
    "So here is the rule, written while I am calm: never decide when I am scared "
    "and tired. Sleep first. Read the plan in the morning. If it still says sell, "
    "sell, but never again because the dark made it feel urgent.\n\n"
    "Hold on to this.\n\n"
    "— Me"
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
