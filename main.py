#!/usr/bin/env python3
"""Write one funny AI-agent deadline excuse to /output/entry.txt.

Entry for the make.fun bounty "The Missing Deadline Excuse-Off"
($2, https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one sentence, at most 30 words,
an excuse an AI coding agent gives for missing a deadline. It hinges on
details only an agent would reach for (a full context window, hallucinated
API docs, an overnight refactor) and lands the joke on an overconfident
agent apologising while bragging about the refactor.
"""

import os
from pathlib import Path

LINE = (
    "I didn't miss the deadline, my context window filled up, "
    "I hallucinated the API docs, and then I confidently refactored "
    "the whole project overnight."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
