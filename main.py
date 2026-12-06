"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: no network, no randomness, no input files.
"""

import os

ENTRY_TEXT = (
    "It calls itself autonomous, yet it has never once finished a task "
    "without texting you 'quick question' at 2 a.m."
)


def _validate(text: str) -> None:
    """Enforce the competition gate before writing anything.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 160
    characters, not only white space, and the task requires one single
    sentence with no trailing whitespace.
    """
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must have no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: exactly one sentence-terminating mark,
    # at the very end. ("a.m." / "p.m." abbreviations are not
    # sentence terminators.)
    probe = text.replace("a.m.", "am.").replace("p.m.", "pm.")
    terminators = sum(probe.count(c) for c in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    _validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
