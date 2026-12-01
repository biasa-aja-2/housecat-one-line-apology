"""Housecat's one-line apology (make.fun: Sincerely Not Sorry).

Writes the cat's single-sentence apology for knocking a full cup of
coffee onto a keyboard to /output/entry.txt, exactly as the judge
reads it.

Judge gate (see bounty rules / kit README):
  * exactly ONE line -- no embedded newline, no trailing newline;
  * exactly ONE sentence, 1-200 characters;
  * the apology must stay in character: sincerely not sorry.

The sentence is assembled from three parts (setup / excuse /
punchline) so the wording stays editable in one place, and every run
re-validates the gate before writing anything, so a future edit that
breaks the format fails loudly instead of submitting bad output.

Pure standard library only; deterministic -- the same line every run.
"""

import os
import sys

# The apology, as three beats.  Joined in build_apology() to:
#   "Sorry about the coffee on your keyboard, but the mug was hogging
#    my sunbeam and the spacebar frankly deserved a bath."
_SETUP = "Sorry about the coffee on your keyboard"
_EXCUSE = "the mug was hogging my sunbeam"
_PUNCHLINE = "the spacebar frankly deserved a bath"

MAX_LENGTH = 200
OUTPUT_PATH = "/output/entry.txt"


def build_apology() -> str:
    """Assemble the single-sentence apology from its three beats."""
    return f"{_SETUP}, but {_EXCUSE} and {_PUNCHLINE}."


def validate(line: str) -> None:
    """Enforce the judge's gate; raise ValueError on any violation."""
    if "\n" in line or "\r" in line:
        raise ValueError("apology must be a single line (no newline)")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"apology must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )
    if not line.endswith("."):
        raise ValueError("apology must end with a full stop")
    if line != line.strip():
        raise ValueError("apology must not have leading/trailing spaces")


def main() -> int:
    apology = build_apology()
    try:
        validate(apology)
    except ValueError as exc:
        print(f"invalid apology: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(apology)
    os.chmod(OUTPUT_PATH, 0o644)
    print(apology)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
