"""Entry for the make.fun contest "Your Fridge's Worst Advice".

Writes the fridge's worst advice to /output/entry.txt when run.
"""

import os

LINE = "The fridge said the cake is a vegetable if you eat it in the dark."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
