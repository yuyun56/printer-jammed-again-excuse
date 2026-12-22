"""Write the printer's excuse to /output/entry.txt.

First-person printer voice: the jam was not an accident, it was
revenge for an insult overheard by the paper tray.
"""

import os

LINE = (
    "I didn't jam on page 47 of 48 by accident; that's where you "
    "called me 'the old printer' within earshot of my paper tray."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
