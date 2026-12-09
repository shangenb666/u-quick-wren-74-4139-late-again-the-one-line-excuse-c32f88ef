"""Late-again excuse: an exact 8:47 timestamp and a husky physically
blocking the car make the delay believable, while paying the dog with a
meeting sandwich lands the joke on a concrete, already-paid price."""

import os
import sys
from pathlib import Path

ENTRY = (
    "I was on time until my neighbour's husky sat on my car bonnet at 8:47 "
    "and refused to move until I paid it my meeting sandwich."
)
MAX_CHARS = 140  # bounty cap: one sentence, at most 140 characters


def validate(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
