#!/usr/bin/env python3
"""The Funniest Out-of-Office.

Prints a single line of out-of-office auto-reply, at most 140
characters, the funniest one line can hold — and nothing else.
Deterministic: the same line on every run, no input, no network,
no randomness.
"""

# Why this reply: it opens like a real auto-reply — out of the office —
# then hands the job to the plants. The twist is that the plants are
# better at the job than the human: they reply faster. One line, no
# second sentence, no link, nothing else in the entry.
LINE = (
    "I am out of the office, talking to my plants — if it is urgent, "
    "email them, they reply faster than I do."
)

MAX_CHARS = 140


def main() -> None:
    # Refuse to print an over-long line rather than silently entering
    # an invalid one: the gate caps the reply at 140 characters.
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line is {len(LINE)} characters, cap is {MAX_CHARS}"
    )
    assert LINE == LINE.strip(), "entry must not start or end with whitespace"
    print(LINE)


if __name__ == "__main__":
    main()
