"""Fortune in One Breath -- emit the one-line entry.

Rebuilt from scratch: the sentence is assembled from short phrases
instead of stored whole, so the wording lives in the pieces.
Standard library only, Python 3.13, fully deterministic.
"""

import os


def build_sentence() -> str:
    phrases = [
        "The notification",
        "can wait;",
        "the moment in front of you",
        "cannot.",
    ]
    return " ".join(phrases)


def emit() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    sentence = build_sentence()
    if not 1 <= len(sentence) <= 80:
        raise ValueError("entry must be 1-80 characters, got %d" % len(sentence))
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)


if __name__ == "__main__":
    emit()
