"""One-Line Memecoin Pitch.

Writes one funny one-sentence pitch for an invented memecoin to
/output/entry.txt. Gate: UTF-8 text, 1-160 characters, not only
whitespace, a single line, no title, no explanation.
"""

import os

LINE = (
    "ReplyAllCoin ($REPLYALL) pays dividends every time someone "
    "replies-all 'thanks!' to a 400-person email, because chaos is "
    "the only utility that scales."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
