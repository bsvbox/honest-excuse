"""Write one honest excuse for missing a deadline."""

import os

LINE = (
    "I finished the easy 10% on Monday, rode that glow through three "
    "days of coffee and tab-switching, then met the other 90% at 9pm "
    "last night like strangers."
)


def check(line: str) -> None:
    # The gate is one UTF-8 line of 1 to 280 characters.
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    assert line.strip() == line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
