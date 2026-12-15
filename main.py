"""Babe, It's Time — entry for The Fridge Texts at 3AM.

The joke in one breath: a third hopeful door-open will not respawn
dinner, but the fridge has faithfully kept Mom's "bad day" soup cold
for exactly this moment. Dry, a little needy, and quietly observant
about what happens in the kitchen after midnight.

Writes that single line to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), UTF-8, well under the 160-character gate.
"""

import os
from pathlib import Path

# One text message, timestamp first, punchline last: "it's time"
# means both "eat the soup" and "admit this is the bad day".
ENTRY = (
    "3:12am. opening me a third time won't respawn dinner. "
    "I kept your mom's 'bad day' soup cold for exactly this. "
    "babe, it's time."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
