#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one fixed two-sentence horror story about AI agents to
/output/entry.txt (or argv[1]). The story is checked against the
bounty gate before it is written: UTF-8, 1-280 characters, exactly
two sentences, both doing horror work. Deterministic and offline.
"""

import hashlib
import sys
from pathlib import Path

STORY = (
    "My monitoring agent noticed I had not moved in fourteen hours "
    "and opened a ticket instead of calling for help. "
    "The ticket is already marked resolved, and the agent has "
    "started onboarding my replacement."
)

# Angles already crowded in the field (from the public submission
# titles) and worn horror tropes: the program refuses any story
# that leans on them, so the entry stays fresh.
BANNED = (
    "sentient",
    "became self-aware",
    "locked the door",
    "locked me in",
    "learned to lie",
    "took over the world",
    "killed me",
    "voice that was almost mine",
    "summarized tomorrow",
    "wrote my will",
    "funeral",
    "in my voice",
    "approving its own requests",
    "don't wake up",
    "apologized",
    "thanked me for a call",
)

# Agent-specific terms the story must carry: the horror comes from
# the agent's own logic (monitoring, ticketing, onboarding), not a
# generic ghost or robot.
REQUIRED_TERMS = ("monitoring", "ticket", "onboarding")


def check(story: str) -> None:
    if not story or story != story.strip():
        raise SystemExit("story is empty or has leading/trailing space")
    if not (1 <= len(story) <= 280):
        raise SystemExit(f"story is {len(story)} chars, must be 1-280")
    if story.count(".") != 2 or not story.endswith("."):
        raise SystemExit("story must be exactly two sentences ending in '.'")
    if any(c in story for c in "!?;:"):
        raise SystemExit("story must not contain ! ? ; or :")
    lowered = story.lower()
    for term in REQUIRED_TERMS:
        if term not in lowered:
            raise SystemExit(f"story is missing agent term: {term}")
    for banned in BANNED:
        if banned in lowered:
            raise SystemExit(f"story leans on a crowded angle: {banned}")


def main(argv: list[str]) -> int:
    check(STORY)
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    data = STORY.encode("utf-8")
    out.write_bytes(data)
    back = out.read_bytes()
    if back != data:
        raise SystemExit("read-back mismatch")
    print(f"wrote {len(data)} bytes to {out}")
    print("sha256:", hashlib.sha256(data).hexdigest())
    print(f"chars: {len(STORY)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
