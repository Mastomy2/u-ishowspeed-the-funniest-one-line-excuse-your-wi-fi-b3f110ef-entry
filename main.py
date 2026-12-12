"""Write the router's one-line excuse for dropping the connection."""

import os

LINE = (
    "I didn't drop you \u2014 I demoted you to the guest network after you "
    "shared my password with the babysitter, the plumber, and a man named Greg."
)


def main() -> None:
    # Gate: one English line, 1-200 characters, no newline.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
