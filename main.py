"""Entry for make.fun "Late Line, Big Laugh".

Writes the funniest excuse for being late to work, to /output/entry.txt.
"""

import os

LINE = "I set 14 alarms. All 14 of us overslept."


def main() -> None:
    # Enforce the bounty gate ourselves: 1-200 chars, one line, not blank.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
