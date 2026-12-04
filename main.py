"""The Headline From Crypto's Last Day.

Writes a single newspaper headline for crypto's last day to
/output/entry.txt, one line, UTF-8, no explanation attached.
"""

import os

HEADLINE = "Crypto, 17, Dies; Family Asks That in Lieu of Flowers, You Send More Bitcoin"


def main() -> None:
    headline = HEADLINE.strip()
    assert headline, "headline must not be empty"
    assert "\n" not in headline, "headline must be a single line"
    assert 1 <= len(headline) <= 200, "headline must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(headline)
    print(headline)


if __name__ == "__main__":
    main()
