"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters, one line).
"""

import os
from pathlib import Path

# Original prediction, written for this competition.
# Honest hedge ("I expect ... probably, not certainly"), a checkable
# threshold (1% of on-chain volume, a 100+ BTC agent-run treasury),
# and a concrete claim about how Bitcoin and AI agents interact.
LINE = (
    "By the end of 2027, I expect AI agents to move at least 1% of "
    "Bitcoin's on-chain volume on their own \u2014 probably, not certainly "
    "\u2014 including the first agent-run treasury holding over 100 BTC."
)


def validate(path: Path) -> str:
    """Re-read the written file and enforce the competition gate:
    UTF-8 text, 1 to 200 characters, not only white space, one line."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not UTF-8
    body = text.rstrip("\n")
    if not body.strip():
        raise SystemExit(f"FAIL: {path} is empty or only whitespace")
    if len(body) > 200:
        raise SystemExit(f"FAIL: {path} is {len(body)} chars, over the 200 limit")
    if "\n" in body or "\r" in body:
        raise SystemExit(f"FAIL: {path} is not a single line")
    return body


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    checked = validate(target)
    print(f"Wrote {len(checked)} characters to {target} (gate check passed)")


if __name__ == "__main__":
    main()
