#!/usr/bin/env python3
"""Write the one-line entry for the make.fun wallet-after-payday bounty."""

from pathlib import Path

ENTRY = (
    "Yesterday I held £1,940 like a king; then £925 rent, the £47 gym I ghost, "
    "and a £118 Steam sale emptied me — now I fold in half, bowing to the overdraft."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    # Byte-level round-trip: catches any encoding or newline translation.
    if OUTPUT.read_bytes() != ENTRY.encode("utf-8"):
        raise RuntimeError("round-trip verification failed")
    written = ENTRY
    print(f"wrote {len(written)} characters to {OUTPUT}")


if __name__ == "__main__":
    main()
