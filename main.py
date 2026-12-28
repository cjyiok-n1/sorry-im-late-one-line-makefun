"""Sorry I'm late one line, 116 of 160 characters (make.fun entry)."""

import os

ENTRY = "Sorry, I read this at 9:04, wrote three replies in the shower, and apparently sent every one of them to the ceiling."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
