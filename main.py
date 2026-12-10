"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one line, at most 180 characters, to /output/entry.txt.
The line takes the human side: the everyday apps we open
aren't the ones with the most features — they're the ones someone
cared enough to say no to.

The output gate requires /output/entry.txt to hold UTF-8 text of
1 to 180 characters, not only whitespace, so this program writes
exactly the line, with no trailing newline, and asserts the length
before writing so a drifted line fails loudly.
"""

import os

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, "
    "because the apps we open aren't the ones with the most "
    "features — they're the ones someone cared enough to say no to."
)


def main() -> None:
    sentence = SENTENCE.strip()
    assert 1 <= len(sentence) <= 180, len(sentence)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
