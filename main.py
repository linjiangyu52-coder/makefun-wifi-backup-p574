"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (the whole entry) to /output/entry.txt.
The gate wants UTF-8 text of 1 to 240 characters; the judge wants a
single sentence, no links, no account names, no personal details and
no file references, stating a plan for when the Wi-Fi dies completely.

The joke: the backup plan is bureaucratic revenge. Nobody has ever
read the terms and conditions they accepted, so reading them aloud,
chapter by chapter, is a threat even a router would reconnect to
escape. It is specific (2019, chapter by chapter), it escalates, and
the punchline lands on the last three words.
"""

import os
import re
import sys

SENTENCE = (
    "When the Wi-Fi dies, I'll read the router the terms and conditions "
    "I blindly accepted in 2019, out loud, chapter by chapter, until it "
    "reconnects to make me stop."
)

MAX_CHARS = 240
BANNED = ("http", "www.", "@", ".txt", ".py", ".md", "/")


def check(sentence: str) -> list[str]:
    """Return every way the sentence breaks the stated limits."""
    problems = []
    if not 1 <= len(sentence) <= MAX_CHARS:
        problems.append(f"length {len(sentence)} outside 1..{MAX_CHARS}")
    if sentence != sentence.strip() or "\n" in sentence:
        problems.append("must be one line with no surrounding space")
    # One sentence: exactly one terminal punctuation mark, at the end.
    if not re.fullmatch(r"[^.!?]+[.!?]", sentence):
        problems.append("must be exactly one sentence")
    lowered = sentence.lower()
    for token in BANNED:
        if token in lowered:
            problems.append(f"contains banned token {token!r}")
    if "wi-fi" not in lowered:
        problems.append("must stay on the Wi-Fi outage subject")
    return problems


def main() -> int:
    problems = check(SENTENCE)
    if problems:
        for problem in problems:
            print(f"entry check failed: {problem}", file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)
    print(f"({len(SENTENCE)} characters, written to {out_path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
