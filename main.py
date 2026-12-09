"""A Dog's One-Line Yelp Review — entry program (stdlib only).

Writes one 171-character line to $MAKEFUN_OUTPUT_DIR/entry.txt
(plus a mirror answer.txt), then reads both files back and verifies
them byte-for-byte.

The joke: the dog reviews the five-second rule from the floor's
point of view. Cheese hits the floor, the human screams "NO!",
the dog hears "GO!", inhales it in 0.4 seconds — then files a
five-star review declaring the floor the best restaurant in the
house. The punchline lands on the last line: the dog would steal
again, and means it as praise.
"""

import hashlib
import os
import sys

LINE = (
    "Five stars. Cheese hit the floor, my human screamed 'NO!' "
    "\u2014 I heard 'GO!' and inhaled it in 0.4 seconds. "
    "The floor is the best restaurant in this house; would steal again."
)


def check_line(line: str) -> None:
    """Gate checks on the line itself before anything is written."""
    assert line == line.strip(), "line must not start/end with whitespace"
    assert "  " not in line, "line must not contain double spaces"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line) <= 200, f"length {len(line)} outside 1..200"
    assert line.endswith("."), "line must end with a full stop"


def write_files(out_dir: str, payload: str) -> tuple[str, str]:
    """Write entry.txt and a mirror answer.txt, return both paths."""
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")
    for path in (entry_path, answer_path):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    return entry_path, answer_path


def verify_files(paths: tuple[str, str], payload: str, line: str) -> None:
    """Read both files back and check they hold exactly the payload."""
    for path in paths:
        with open(path, "r", encoding="utf-8") as fh:
            back = fh.read()
        assert back == payload, f"{path} read-back mismatch"
        assert back.rstrip("\n") == line, f"{path} content mismatch"
    raw = open(paths[0], "rb").read()
    assert raw == payload.encode("utf-8"), "entry.txt bytes mismatch"
    raw_mirror = open(paths[1], "rb").read()
    assert raw_mirror == raw, "answer.txt bytes differ from entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    check_line(LINE)

    payload = LINE + "\n"
    paths = write_files(out_dir, payload)
    verify_files(paths, payload, LINE)

    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"chars: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"sha256: {digest[:16]}")
    print(f"wrote: {paths[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
