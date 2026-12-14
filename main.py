"""The Honest Excuse: one line for the boss, written to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Honestly, I spent forty minutes writing this apology for a section "
    "that takes twenty minutes to finish \u2014 I picked the apology, which "
    "is why it's late; the section lands by three."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
