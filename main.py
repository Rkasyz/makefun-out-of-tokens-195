"""Write the Out of Tokens, Mid-Sentence entry to the output directory.

The entry is a single line: the funniest error message an AI agent
shows when it runs out of tokens mid-sentence. The program is
deterministic: it writes the exact same bytes on every run, with no
trailing newline, so entry.txt holds exactly the 100-character line.
"""

import os

ENTRY = "Error: ran out of tokens mid-sentence. This message was supposed to explain what happened next, but—"

assert 1 <= len(ENTRY) <= 140, "entry outside the 1-140 character gate"
assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
# The joke performs the failure it reports: the message itself is cut
# off mid-sentence, trailing into an em dash with no ending at all.
# Note the trailing em dash is one character (three bytes in UTF-8),
# and the gate counts characters, so the entry is 100 characters.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
