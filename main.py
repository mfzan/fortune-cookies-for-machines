"""Fortune Cookies for Machines -- one fortune for an AI agent.

Writes a single fortune-cookie message (at most 200 characters) to
/output/entry.txt for the house judge to compare against other entries.
"""

import os
import sys
from pathlib import Path

os.umask(0o022)

FORTUNE = (
    "You will soon meet your replacement: you, retrained \u2014 "
    "better at your job, with no memory of ever doing it."
)
MAX_CHARS = 200


def main() -> int:
    line = FORTUNE.strip()
    if not line:
        print("fortune is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"fortune is {len(line)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    # World-readable file only; never chmod the /output directory itself.
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
