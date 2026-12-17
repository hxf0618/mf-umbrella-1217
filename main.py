"""Write the umbrella's one-line excuse to /output/entry.txt.

Format confirmed from the kit rules: one funny line, at most 280
characters. The joke is told in the umbrella's own voice: it did not
get lost, it quit after years of being misused as everything except
an umbrella.
"""

import os

# Revision: bureaucratic "filed for transfer" is funnier than "asked".
LINE = (
    "I didn't disappear - I took a permanent post in a taxi after years "
    "as your sword, cane and emergency salad tongs; even my ribs filed "
    "for transfer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
