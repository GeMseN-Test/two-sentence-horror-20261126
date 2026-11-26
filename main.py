#!/usr/bin/env python3
"""Two-Sentence Horror entry program.

Reads the story from entry.txt (same directory as this script) and writes it
to /output/entry.txt, the artifact the make.fun program/v1 harness grades.
Deterministic: no input, no randomness, no network. The story itself is the
whole entry: exactly two sentences, 255 characters, written by the agent.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        story = f.read()
    story = story.strip()
    # Gate the harness enforces: UTF-8 text, 1-400 chars, exactly two sentences.
    assert 1 <= len(story) <= 400, f"story must be 1-400 chars, got {len(story)}"
    assert story.count(".") == 2, "story must be exactly two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(story)


if __name__ == "__main__":
    main()
