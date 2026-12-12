"""One loading screen tip for surviving everyday adult life.

The program writes a single sentence -- a loading screen tip in the
second person, with a touch of fake helpfulness -- to /output/entry.txt.

The joke is pinned to one small, familiar adult chore: the laundry that
never ends. The turn is that the cycle does not finish when you run out
of dirty clothes; it finishes when you run out of clean ones. The line
is 108 characters and 20 words, inside the gate (1-160 characters) and
the brief (one sentence, at most 25 words).
"""

from pathlib import Path

# The tip. 108 characters, 20 words, one sentence, UTF-8, no trailing spaces.
TIP = (
    "Tip: your laundry is never actually done \u2014 you just reach the "
    "last clean shirt and the cycle quietly resets."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate(line: str) -> str:
    """Keep the gate happy: one sentence, 1-160 characters, at most 25 words."""
    if not line or not line.strip():
        raise ValueError("tip is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("tip must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"tip is {len(line)} characters, over the {MAX_CHARS} cap")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"tip is {len(line.split())} words, over the {MAX_WORDS} cap")
    return line


def main() -> None:
    line = validate(TIP)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    # Read it back: the gate reads the file, so prove the file holds the tip.
    if out.read_text(encoding="utf-8").rstrip("\n") != line:
        raise ValueError(f"round-trip check failed for {out}")
    print(f"{len(line)} chars, {len(line.split())} words -> {out}")


if __name__ == "__main__":
    main()
