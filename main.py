"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt: the excuse
for replying "k" to a three-paragraph message.

The line is one sentence in the replier's own first-person voice: a setup
(read the whole message, drafted a reply, deleted it four times) that twists
into a deadpan punchline (the thumb filed a formal complaint and settled the
case with a single letter). Specific, vivid, one twist at the end.
Deterministic and offline: no input, no network, no randomness — the same
line every run.
"""

import os

# The entry: one line, no second sentence, no hashtag, no stage direction.
LINE = (
    "I read all three paragraphs, started a reply, deleted it four times, "
    "and then my thumb filed a formal complaint and settled the case with "
    "one letter: k."
)

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main() -> None:
    """Write the entry line exactly, with no trailing newline."""
    text = LINE
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (e.g. dev machine): same bytes.
        os.makedirs(os.path.dirname(LOCAL_FALLBACK), exist_ok=True)
        path = LOCAL_FALLBACK
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
