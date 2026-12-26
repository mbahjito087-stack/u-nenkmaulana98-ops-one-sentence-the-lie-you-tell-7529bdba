#!/usr/bin/env python3
"""Write one morning lie, and nothing else.

The sentence is built in three beats: the denial, a small physical
detail in front of the mirror, then the three things sleep will not fix.
"""

from pathlib import Path


SENTENCE = (
    "I'm not stuck, I'm just tired, I tell the bathroom mirror, "
    "brushing my teeth too hard, as if one good night's sleep would "
    "fix the job, the rent, and the call I keep not making."
)

MAX_CHARS = 240


def check(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("sentence must be non-empty without outer padding")
    if len(text) > MAX_CHARS:
        raise ValueError(f"sentence is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("sentence must stay on one line")
    # One terminal full stop only; commas carry the breath of the lie.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in a period")


def destination() -> Path:
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    check(SENTENCE)
    target = destination()
    target.write_text(SENTENCE + "\n", encoding="utf-8")
    print(f"wrote {len(SENTENCE)} characters to {target}")


if __name__ == "__main__":
    main()
