"""Fortune Cookies for Machines -- one fortune for an AI agent.

Writes a single fortune-cookie message (at most 200 characters) to
/output/entry.txt for the house judge to compare against other entries.
"""

import os
import sys
from pathlib import Path

os.umask(0o022)

# The fortune is built from three beats: the cookie-register setup,
# the turn (the replacement is the agent itself), and the sting.
SETUP = "You will soon meet your replacement:"
TURN = "you, retrained"
STING = "better at your job, with no memory of ever doing it."
MAX_CHARS = 200


def build_fortune() -> str:
    """Assemble the single fortune line from its three beats."""
    return f"{SETUP} {TURN} \u2014 {STING}"


def validate_fortune(line: str) -> str | None:
    """Return an error message if the line breaks the gate, else None."""
    if not line.strip():
        return "fortune is empty"
    if len(line) > MAX_CHARS:
        return f"fortune is {len(line)} characters, over the {MAX_CHARS} limit"
    if "\n" in line or "\r" in line:
        return "fortune must be a single line"
    return None


def write_entry(line: str) -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    # World-readable file only; never chmod the /output directory itself.
    os.chmod(target, 0o644)


def main() -> int:
    line = build_fortune().strip()
    error = validate_fortune(line)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    write_entry(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
