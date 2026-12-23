"""Write the elevator's one-line excuse to /output/entry.txt."""

import os

# Revised after the first test run (156 chars, punchline too generic):
# concrete count of button-stabs, machine voice, laugh in the back half.
LINE = (
    "I stopped between 6 and 7 because the man from 7 stabs my "
    "door-close button nine times a ride, so today I am giving "
    "his finger the day off."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
