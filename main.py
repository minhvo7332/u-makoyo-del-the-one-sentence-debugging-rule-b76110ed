#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt for make.fun's "The One-Sentence Debugging Rule"
bounty (u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

The rule names a real trap -- silent success: a step that reports
success while changing nothing -- and hands over a concrete move a
developer or AI coding agent can apply the same day: verify the
artifact the step was supposed to change actually changed, instead
of trusting the exit code or the green checkmark.
"""

import os

RULE = (
    "Treat every success as unproven until you can see the change it "
    "promised: check the file, row, or record actually changed, "
    "not just the exit code."
)


def main() -> None:
    assert 1 <= len(RULE) <= 200, f"rule must be 1-200 chars, got {len(RULE)}"
    assert RULE.count(".") == 1 and RULE.endswith("."), "rule must be one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RULE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
