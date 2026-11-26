"""Write a deadpan weather forecast for an invented city.

The entry is one line of 153 characters, inside the 160 limit: an absurd
but believable broadcast forecast for a city that does not exist,
with a concrete detail that makes the place feel real.
"""

import os

ENTRY = (
    "In Blundermere, expect a high of 61 with scattered confetti showers, "
    "clearing by 4 p.m. as the mayor's 900-foot inflatable duck deflates "
    "over the harbor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
