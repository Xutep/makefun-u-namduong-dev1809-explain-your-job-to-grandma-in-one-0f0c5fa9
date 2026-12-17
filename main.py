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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(words)} words, {len(LINE)} characters")


if __name__ == "__main__":
    main()
