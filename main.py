#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes the entry sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The sentence is the entry; the program only writes it.
"""
import os

SENTENCE = (
    "Give every daily check-in a visible streak flame that grows hotter "
    "with each consecutive day, with the flame and the streak count shown "
    "on the public profile, so protecting the streak becomes the reason "
    "to come back tomorrow."
)

def main():
    # The gate allows 1-240 characters; fail loudly if the sentence ever
    # drifts out of that range instead of submitting an invalid entry.
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit(f"sentence is {len(SENTENCE)} chars, must be 1-240")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
