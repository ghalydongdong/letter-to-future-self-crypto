#!/usr/bin/env python3
"""Entry for make.fun's "Letter to Your Future Self: One Crypto Lesson".

Writes a short letter to the entrant's future self about one crypto
lesson, to /output/entry.txt. Gate: 1-500 UTF-8 characters.
"""

import os

ENTRY = (
    "Dear future me — remember the night at 2 a.m., phone glowing in the "
    "dark, when you panic-sold at the very bottom because the red candles "
    "scared you, then watched the chart double without you. The lesson was "
    "never timing; it was that fear is the worst trader you will ever hire. "
    "Hold the plan, not the panic. — Me, still learning."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
