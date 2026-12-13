"""Bitcoin Next Friday: one exact number, one market reason."""

import os

CALL = (
    "$94,250 next Friday: ETF desks absorb every dip under $92,000 and "
    "leveraged longs were flushed twice this week, so spot bids set "
    "the floor."
)


def place_call() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    place_call()
