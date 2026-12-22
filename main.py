#!/usr/bin/env python3
# Entry: fry the egg in butter until edges lace into golden crepe-lips, then serve with just flaky salt for a shatter-crisp/yolk contrast.
"""One Egg, One Seriously Upgraded Breakfast — entry."""

import os


def main():
    entry_text = (
        "Fry the egg in butter until edges lace into golden crepe-lips, then serve with "
        "just flaky salt — those shatter-crisp margins around jammy yolk taste like a restaurant trick.\n"
    )

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text)


if __name__ == "__main__":
    main()
