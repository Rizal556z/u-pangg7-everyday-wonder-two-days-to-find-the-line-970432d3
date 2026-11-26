"""Everyday Wonder, Two Days to Find the Line — make.fun bounty
u-pangg7-everyday-wonder-two-days-to-find-the-line-970432d3.

Pure-stdlib Python. Writes exactly one sentence to /output/entry.txt:
a small moment of wonder in everyday life, at most 200 characters,
no trailing newline.
"""

import os

MAX_LEN = 200

ENTRY = (
    "The lift mirror caught me mid-yawn, and for one floor "
    "I was a stranger politely holding the door open for myself."
)


def validate(path: str) -> str:
    """Re-read the written file and assert the competition gate.

    Gate: UTF-8 text of 1 to 200 characters, not only white space.
    Entry shape: exactly one sentence, no trailing newline.
    """
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    assert 1 <= len(text) <= MAX_LEN, f"char count {len(text)} outside 1-{MAX_LEN}"
    assert text.strip(), "entry is only white space"
    assert not text.endswith("\n"), "trailing newline after the sentence"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "?" not in text and "!" not in text, "one sentence only"
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    text = validate(path)
    print(f"Wrote {path}: {len(text)} chars, 1 sentence")


if __name__ == "__main__":
    main()
