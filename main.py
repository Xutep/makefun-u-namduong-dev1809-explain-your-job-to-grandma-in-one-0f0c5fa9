"""Write one grandma-friendly line explaining a modern job."""

import os

LINE = (
    "Grandma, I'm a prompt engineer: I type please nicely to a robot "
    "that does my homework, then fix its six-fingered drawings before "
    "the boss sees."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(words)} words, {len(LINE)} characters")


if __name__ == "__main__":
    main()
