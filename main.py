"""Write a one-line Bitcoin price call for next Friday.

The line is assembled from the call itself and the single reason behind
it, then checked against the competition gate (at most 160 characters)
before it is written.
"""

CALL = "BTC $46,800 next Friday"
REASON = (
    "the $48,288 rebound is being sold into $238M of ETF outflows, "
    "so rallies meet supply before $50,000 can be reclaimed"
)
MAX_CHARS = 160


def build_line() -> str:
    return f"{CALL}: {REASON}."


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
