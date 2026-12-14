"""Write the one-line late excuse entry for the make.fun bounty.

The gate accepts UTF-8 text of 1-160 characters in /output/entry.txt.
The line was chosen for a specific, escalating absurdity with the
punchline at the end, rather than a generic traffic or alarm excuse.
"""

import os
from pathlib import Path

# One sentence, well under the 160-character gate.
ENTRY = (
    "Sorry I'm late — a pigeon followed me home, told its friends, "
    "and I had to negotiate my release with the whole committee."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Write the entry directly to its final path, world-readable.

    The grader runs as a different user, so the file is created at the
    destination itself (no temporary file) and chmodded 0644.
    """
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay on one line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    write_entry()
