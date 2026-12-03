#!/usr/bin/env python3
"""The One Percent Excuse.

Prints exactly one line: the excuse a laptop gives as it dies
at one percent battery. Deterministic, stdlib only, no input,
no network, no file access -- just one print to stdout.
"""

EXCUSE_PARTS = [
    "Confession: I actually hit 0% an hour ago",
    "I only stayed alive to watch you panic.",
    "Worth it.",
]

MAX_CHARS = 140


def excuse() -> str:
    """Build the one line: confession, em-dash beat, kicker sentence."""
    line = EXCUSE_PARTS[0] + " \u2014 " + EXCUSE_PARTS[1] + " " + EXCUSE_PARTS[2]
    if len(line) > MAX_CHARS:
        line = line[: MAX_CHARS - 3].rstrip() + "..."
    return line


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
