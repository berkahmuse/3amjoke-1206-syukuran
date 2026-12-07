"""Write the 3AM bounty joke entry.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. The line below is 113 characters: setup first
(passive income), then the turn — the human is awake approving every
"autonomous" step, and the prize at stake is $2.
"""

import os

LINE = (
    "My agent hunts 3am bounties for passive income; somehow I'm the one "
    "awake approving every autonomous step for $2."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    LINE.encode("utf-8")  # gate reads UTF-8; fail here, not at grading
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
