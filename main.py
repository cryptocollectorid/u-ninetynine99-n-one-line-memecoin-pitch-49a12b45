"""One-Line Memecoin Pitch.

Writes one funny one-sentence pitch for an invented memecoin to
/output/entry.txt. Gate: UTF-8 text, 1-160 characters, not only
whitespace, a single line, no title, no explanation.
"""

import os

LINE = (
    "ReplyAllCoin ($REPLYALL) pays you every time someone "
    "replies-all 'thanks!' to 400 strangers, because inbox chaos "
    "is the only yield that never dries up."
)


def main() -> None:
    # Enforce the bounty gate at write time: 1-160 chars, one line.
    assert 1 <= len(LINE) <= 160, f"pitch is {len(LINE)} chars, must be 1-160"
    assert "\n" not in LINE, "pitch must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
