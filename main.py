"""Funniest late excuse, one sentence.

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), validating it against the gate first.
"""

import os

MIN_LENGTH = 1
MAX_LENGTH = 199
ENTRY_FILE = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

ENTRY_TEXT = "A goose stole my security badge, flew it onto the roof, and now the goose has clearance and I do not."


def validate_entry(text):
    """Validate the entry text against the gate.

    Raises ValueError with a specific message on the first failing rule.
    """
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry length must be between {MIN_LENGTH} and {MAX_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError(
            "entry must be a single line with no newline or carriage return characters"
        )
    if text.endswith("\n") or text.endswith("\r"):
        raise ValueError("entry must not have a trailing newline")
    # One sentence only: no other sentence terminators may appear.
    if "?" in text or "!" in text:
        raise ValueError("entry must contain exactly one sentence, with no '?' or '!'")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError(
            "entry must contain exactly one sentence, ending with a single period"
        )


def main():
    validate_entry(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILE)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    with open(path, "rb") as f:
        data = f.read()
    if data != ENTRY_TEXT.encode("utf-8"):
        raise ValueError("bytes on disk differ from the entry text")
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
