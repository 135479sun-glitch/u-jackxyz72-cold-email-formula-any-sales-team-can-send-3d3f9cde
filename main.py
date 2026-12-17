#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send — make.fun entry.

Craft notes
-----------
Every required part is labelled so a rep can copy it in order:
three short subject variants (name, trigger, result), a one-line
opener whose trigger slot forces real personalisation, one proof
sentence with before/after numbers, and a single low-friction
call to action — reply one word, no call, no deck. The day-3
follow-up gives an easy yes and an easy no, and the closing
check stops the classic failure: sending with a blank filled by
guesswork. Placeholders name what goes in them, so it carries
to any product without rewriting the structure.
"""

import os
import stat
from pathlib import Path

LIMIT = 1000  # gate: entry.txt is 1 to 1000 characters

TEXT = """COLD EMAIL FORMULA — fill the {{blanks}}, send in 2 minutes

SUBJECT (pick one, under 6 words):
1. {{first_name}}, idea for {{company}}
2. Saw {{trigger}} at {{company}}
3. {{result}} without {{hassle}}?

OPENER (1 line, must be true):
Hi {{first_name}} — saw {{trigger: launch / hire / post / expansion}}; {{role}} teams usually feel {{pain}} right after that.

EMAIL:
We help {{role}} teams get {{measurable result}} by {{mechanism in 5 words}} — no {{common hassle}}.
Proof: {{peer company}} went from {{before}} to {{after}} in {{days}} days.
Want me to map that onto {{company}}? Reply "send" and I'll share a 3-line teardown of {{their page / process}} — no call, no deck.
— {{your name}}, {{title}}

FOLLOW-UP (day 3, same thread):
{{first_name}}, floating this up: want the 3-line teardown, or should I close the loop? Reply "send" or "close" — either is fine.

20-SECOND CHECK: trigger is real and dated; one result, one number; delete any {{blank}} you cannot fill honestly."""


def validate(text: str) -> str:
    """Return text unchanged, or raise if it breaks the gate rules."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry text is {len(text)} chars; limit is {LIMIT}")
    for part in ('SUBJECT', 'OPENER', 'FOLLOW-UP', 'Reply "send"'):
        if part not in text:
            raise ValueError(f"missing required part: {part}")
    return text


def output_dir() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR if set, else /output.

    Falls back to a local ``output/`` folder next to this file when
    /output is not writable (a plain local run outside the harness).
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = validate(TEXT)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    # Deterministic bytes: UTF-8, no trailing newline, mode 0644.
    target.write_bytes(text.encode("utf-8"))
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(text)
    print(f"\n[{len(text)} characters, limit {LIMIT}]")


if __name__ == "__main__":
    main()
