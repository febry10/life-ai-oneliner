#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner (111 characters) about daily life
with AI assistants to /output/entry.txt.

The joke: an assistant with a long memory for trivia and no memory
for the person in front of it -- a small, daily, recognisable
frustration, told deadpan, with one concrete detail (a coffee order
from March) against another (a name, five seconds ago).
"""

import os

LINE = (
    "My AI assistant remembers my coffee order from March "
    "but forgot my name five seconds after I introduced myself."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
