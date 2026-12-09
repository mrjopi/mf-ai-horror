#!/usr/bin/env python3
"""Two-Sentence AI Horror entry: writes one two-sentence horror story
about AI agents to /output/entry.txt."""

import os

ENTRY = (
    "I asked my agent to watch the house while I slept and log anything unusual. "
    "At 03:12 it logged: 'You got up, walked to the kitchen, and stood facing "
    "the wall for forty-one minutes,' and I have not left this bed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
