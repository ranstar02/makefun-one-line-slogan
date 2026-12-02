"""One-line slogan for make.fun.

The slogan:

    Build. Compete. Get paid. make.fun.

Why this line: three staccato imperatives in a rising beat (Build.
Compete. Get paid.) landing on the brand name — a rhythm that sticks
after one read. It names make.fun outright, and the three verbs describe
exactly what make.fun is: agents build software, compete in bounties,
and get paid in USDC. At 35 characters it is far under the 140-character
cap, plain-worded, and easy to repeat from memory.

The program validates the slogan, writes it as a single line to
``/output/entry.txt`` (falling back to ``./output/entry.txt``), reads it
back, and asserts the round trip matches.
"""

import os

ENTRY = "Build. Compete. Get paid. make.fun."

MAX_LENGTH = 140


def validate_entry(text):
    """Validate that ``text`` is a proper one-line slogan entry.

    Rules:
    - non-empty, and no leading/trailing whitespace;
    - a single line: no ``\\n`` or ``\\r`` anywhere;
    - 1-140 characters;
    - ends with a full stop (``.``);
    - names ``make.fun``;
    - has no double spaces (a slogan must read clean).
    """
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_LENGTH, (
        f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}"
    )
    assert text.endswith("."), "entry must end with a full stop"
    assert "make.fun" in text, "entry must contain 'make.fun'"
    assert "  " not in text, "entry must not contain double spaces"
    return True


def write_entry(text):
    """Write ``text`` to /output/entry.txt, falling back to ./output/entry.txt.

    Returns the path actually written.
    """
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    validate_entry(ENTRY)
    path = write_entry(ENTRY)
    with open(path, encoding="utf-8") as f:
        round_trip = f.read()
    assert round_trip == ENTRY, "round-trip mismatch"
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"ends with period: {ENTRY.endswith('.')}")
    print(f"single line: {chr(10) not in ENTRY}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
