"""Write this entry's one-line excuse for being late as the artifact."""

import os

LINE = (
    "Sorry I'm late: my calendar said 'free until nine,' and I trusted "
    "it like it had never once lied to me."
)


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    else:
        print(LINE)


if __name__ == "__main__":
    main()
