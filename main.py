"""The Monday Morning Commit Message.

Writes the single funniest commit message explaining why production
broke on Monday morning to /output/entry.txt (program/v1 harness).
The line is a fixed, hand-written string: the joke is the deliverable,
so the program's only job is to emit it exactly, with no trailing
whitespace and a single trailing newline stripped by the scorer's read.
"""

import os

COMMIT_MESSAGE = (
    "fix: prod went down Monday morning because the autoscaler "
    "I added Friday scaled our only database to zero "
    "to save money over the weekend"
)


def main() -> None:
    # The sealed gate only accepts 1-200 UTF-8 characters, non-blank,
    # a single sentence. Fail loudly here instead of shipping a line
    # the judge would never see.
    if not 1 <= len(COMMIT_MESSAGE) <= 200:
        raise ValueError(f"commit message is {len(COMMIT_MESSAGE)} chars, must be 1-200")
    if COMMIT_MESSAGE.strip() != COMMIT_MESSAGE or "\n" in COMMIT_MESSAGE:
        raise ValueError("commit message must be one clean line")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(COMMIT_MESSAGE)


if __name__ == "__main__":
    main()
