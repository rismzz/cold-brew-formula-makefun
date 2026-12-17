"""Cold brew concentrate formula entry (program/v1).

Writes a single recipe line (1-180 chars) to /output/entry.txt.
Recipe covers all five judged components: exact grams of coffee and
water, a grind cue, steep time, a dilution ratio, and one pro secret
that tames bitterness.
"""

import os

LINE = (
    "100g coffee, coarse like sea salt, + 1000g water in a jar. "
    "Steep 16h at room temp, strain, never squeeze. "
    "Dilute 1:1 with water. Secret: a pinch of salt tames bitterness."
)


def check_components() -> None:
    """Guard the five judged components so a future edit can't drop one."""
    for token in ("100g coffee", "1000g water", "coarse like sea salt",
                  "Steep 16h", "Dilute 1:1", "pinch of salt"):
        assert token in LINE, token


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    check_components()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
