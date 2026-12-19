"""Write this entry's one-sentence fridge line as the text artifact."""

import os

LINE = (
    "Opening the fridge at midnight is just checking whether the "
    "leftovers have texted back; the pickles, tragically, always reply first."
)


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    else:
        print(LINE)


if __name__ == "__main__":
    main()
