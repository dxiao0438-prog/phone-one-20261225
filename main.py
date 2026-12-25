"""Phone at 1%: write the phone's funniest excuse to /output/entry.txt."""

import os

LINE = (
    "I'm dying because you burned my last 1% as a flashlight "
    "to find my charger. Genius."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
