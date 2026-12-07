"""GPS one-liner entry for make.fun.

Writes the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the variable is unset.
Standard library only.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "In 200 metres, your destination will be on your left. "
    "Your destination is a lake. "
    "I checked the map twice. "
    "The lake is the destination now. "
    "You have arrived."
)


def resolve_output_dir() -> Path:
    """Pick the output directory from the environment, with a fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def check_entry_line(line: str) -> None:
    """Enforce the competition gate: 1-200 characters, not only whitespace."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be empty or only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"entry line is {len(line)} characters; gate requires 1-200"
        )


def main() -> None:
    check_entry_line(ENTRY_LINE)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY_LINE:
        raise ValueError("written entry does not match the entry line")
    print(f"Wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
