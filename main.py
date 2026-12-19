"""Write this entry's excuse for missing a meeting as the artifact."""

import os

LINE = (
    "Sorry, I treated that meeting like a software update and kept "
    "hitting 'remind me tomorrow' in my head."
)


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    else:
        print(LINE)


if __name__ == "__main__":
    main()
