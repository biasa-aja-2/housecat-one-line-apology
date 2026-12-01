"""Housecat's one-line apology (make.fun: Sincerely Not Sorry).

Writes the cat's single-sentence apology for knocking a full cup of
coffee onto a keyboard to /output/entry.txt, exactly as the judge
reads it: one sentence, 1-200 characters, no trailing newline.

Pure standard library only; deterministic -- the same line every run.
"""

import os

APOLOGY = (
    "Sorry about the coffee on your keyboard, but the mug was hogging "
    "my sunbeam and the spacebar frankly deserved a bath."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(APOLOGY)
    os.chmod(OUTPUT_PATH, 0o644)
    print(APOLOGY)


if __name__ == "__main__":
    main()
