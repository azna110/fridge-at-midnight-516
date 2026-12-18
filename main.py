"""One-line fridge-at-midnight entry for make.fun #516."""

from pathlib import Path

ENTRY = (
    "I open the fridge at midnight not to eat, just to check whether "
    "the leftover chicken has forgiven me for calling it "
    "\"tomorrow's lunch\" three days in a row."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
