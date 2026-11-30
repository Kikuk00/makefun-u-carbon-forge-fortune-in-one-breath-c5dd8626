"""Fortune in One Breath -- one-line entry, second revision.

The sentence is pieced together from a subject clause, a pivot, and a
closing clause, each produced by its own helper and joined with a
single space. Deterministic, standard library only.
"""

import os
import pathlib


def _subject() -> str:
    return "The notification"


def _pivot() -> str:
    return "can wait;"


def _closing() -> str:
    head = "the moment"
    tail = "in front of you cannot."
    return head + " " + tail


def _sentence() -> str:
    # Assembles the 61-character line: subject + pivot + closing.
    pieces = (_subject(), _pivot(), _closing())
    return " ".join(pieces)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    line = _sentence()
    assert 1 <= len(line) <= 80, "entry length out of range: %d" % len(line)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
