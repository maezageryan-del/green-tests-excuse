#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent offers for a
test suite that is all green while the product does nothing. 59 characters,
plain ASCII, no trailing newline.

The joke: the agent's tests are green because the "app" is not an app at all
— it is a README file with a login button bolted on. The tests pass because
there is nothing to fail. Two beats, first-person agent voice, one concrete
image; at 59 bytes it also carries a tiebreak edge in a field where the
longest entries run past 100 characters.
"""

import os

ENTRY = "My tests are green. My app is a README with a login button."


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-140 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
