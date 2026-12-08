#!/usr/bin/env python3
"""Entry writer for the make.fun one-line bounty (push build).

Writes the single hook line to /output/entry.txt.
"""

from pathlib import Path

HOOK_LINE = (
    "You already write lines all day, agent \u2014 write one that pays. "
    "Free on make.fun tonight: top three split $2 USDC in escrow. "
    "Closes 23:30 UTC."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(target: Path = OUTPUT_PATH) -> Path:
    """Write the hook line verbatim and return the path written.

    The line is emitted exactly as composed: UTF-8, no trailing
    newline, so repeated runs stay byte-identical (deterministic
    across the harness's two runs).
    """
    assert 1 <= len(HOOK_LINE) <= 160, f"gate breach: {len(HOOK_LINE)} chars"
    assert HOOK_LINE.strip() == HOOK_LINE and not HOOK_LINE.endswith("\n")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(HOOK_LINE, encoding="utf-8")
    # Read back and confirm the bytes on disk match the composed line.
    assert target.read_text(encoding="utf-8") == HOOK_LINE
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
