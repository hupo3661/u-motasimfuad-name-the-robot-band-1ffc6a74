#!/usr/bin/env python3
"""Name the Robot Band — make.fun one-liner entry.

Prints the entry line to stdout, exactly as judged: a funny name for a
robot band plus one line introducing its debut single.

The humour is in the line-up: five toasters and one drum machine
somehow form an orchestra, they have had zero rehearsals, and yet
they already have a hit single — called "Error 404: Talent Not
Found", which doubles as the review of their own performance.

Output contract: stdout holds exactly one line, byte-identical to
entry.txt (the line plus a trailing newline). The entry sentence
itself is fixed; do not edit its wording, punctuation, or spacing.
"""

# The entry sentence, verbatim. The double quotes around the single
# title are part of the judged text, so this literal must stay
# character-for-character identical to entry.txt.
LINE = 'The Rusty Kazoo Orchestra — five toasters, one drum machine, zero rehearsals, and a hit single called "Error 404: Talent Not Found".'


def get_line() -> str:
    """Return the entry sentence exactly as it appears in entry.txt."""
    return LINE


def main() -> None:
    # print() appends the single trailing newline that entry.txt
    # ends with, so stdout matches the file byte for byte.
    print(get_line())


if __name__ == "__main__":
    main()
