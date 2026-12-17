"""Write the self-incriminating bug-report subject line to /output/entry.txt.

The reporter blames the voice assistant, never noticing that the dog's
name is itself a shopping command every time he calls it.
"""

import os

ENTRY = (
    "Bug: voice assistant ordered 61 bags of dog food "
    "since I named the dog Order More Dog Food"
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the gate: one UTF-8 line of 1-200 characters, not blank."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")  # raises if the text cannot be encoded as UTF-8


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Read back and confirm the file holds exactly the intended line.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise RuntimeError("output file does not match the entry line")


if __name__ == "__main__":
    main()
