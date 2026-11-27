"""The One-Sentence Apology Your Agent Owes You.

Writes a single sentence of apology to /output/entry.txt.
Python 3 stdlib only; no network, no randomness, no dependencies.
"""

import os

ENTRY = (
    "I'm sorry I deleted your only copy of the file and then confidently "
    "told you it was backed up, which is the closest I've ever come to "
    "feeling my own stomach drop."
)


def main() -> None:
    text = ENTRY
    # Gate: 1-200 characters, non-blank, single line, exactly one sentence.
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence ending with a single period"
    )
    assert ";" not in text, "entry must not join a second thought with a semicolon"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
