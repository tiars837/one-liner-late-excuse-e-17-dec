"""Entry for the make.fun bounty: The Funniest One-Line Excuse for Being Late.

Writes one short excuse to /output/entry.txt. The grader mounts /output,
so only its contents are cleared, never the directory itself.
"""

import os
import shutil

EXCUSE = (
    "Sorry I'm late — my neighbor's toddler hid my car keys in the dog's "
    "water bowl, and the dog was sitting on the evidence."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clear_contents(path):
    """Remove everything inside path, leaving the directory itself in place."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # Read back and check the gate: 1-140 UTF-8 characters, not blank.
    with open(OUTPUT_FILE, encoding="utf-8") as handle:
        written = handle.read()
    assert written == EXCUSE
    assert 1 <= len(written) <= 140
    assert written.strip()


if __name__ == "__main__":
    main()
