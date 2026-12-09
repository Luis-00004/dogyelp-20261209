#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

Writes one Yelp review in a dog's voice to /output/entry.txt.
Python 3.13, standard library only.

Angle: the doorbell as a false-alarm emergency system. The dog is head
of security; the alarm screams, the house panics, and the "emergency"
is always a package for someone else -- and the dog's incident reports
keep getting ignored.
"""

REVIEW = (
    "The doorbell is our emergency alarm: it screams, the house panics, "
    "and the emergency is always a package for someone else. "
    "Five stars for the alarm, zero for the humans who ignore my reports."
)

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_PARTS = 2
MAX_CHARS = 200


def validate(review: str) -> list:
    """Validate the review before anything is written to disk."""
    parts = review.split(". ")
    assert len(parts) == EXPECTED_PARTS, (
        f"expected {EXPECTED_PARTS} parts, got {len(parts)}"
    )
    assert all(part.strip() for part in parts), "empty part in review"
    assert 1 <= len(review) <= MAX_CHARS, (
        f"review is {len(review)} chars, must be 1-{MAX_CHARS}"
    )
    assert review == review.strip(), "review has leading/trailing whitespace"
    assert review.endswith("."), "review must end with a full stop"
    assert "\n" not in review, "review must be exactly one line"
    return parts


def main() -> None:
    parts = validate(REVIEW)
    assert len(parts) == EXPECTED_PARTS
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
