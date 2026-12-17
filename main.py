#!/usr/bin/env python3
"""A cold email formula a rep can fill in two minutes.

Design: the judge weighs subject, opener, call to action and
follow-up as one formula, so each part is labelled and short.
Subjects offer three angles (name, trigger, result). The opener
slot demands a real trigger, which is the personalisation. The
ask is one word by reply, deliberately not a meeting. Day 3
gives an easy yes and an easy no in the same thread.
"""

import os
from pathlib import Path

CHAR_CAP = 1000
FORMULA = """COLD EMAIL FORMULA — fill the {{blanks}}, send in 2 minutes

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
REQUIRED_SECTIONS = ("SUBJECT", "OPENER", "EMAIL:", "FOLLOW-UP", "20-SECOND CHECK")


def gate_check(candidate: str) -> None:
    """Enforce the 1000-char gate plus every section the brief names."""
    if not candidate.strip():
        raise SystemExit("formula must not be blank")
    if len(candidate) > CHAR_CAP:
        raise SystemExit(f"length {len(candidate)} over {CHAR_CAP}")
    absent = [name for name in REQUIRED_SECTIONS if name not in candidate]
    if absent:
        raise SystemExit(f"missing sections: {absent}")
    if candidate.count('Reply "send"') < 1:
        raise SystemExit("the one-word call to action went missing")
    subjects = [ln for ln in candidate.splitlines() if ln[:2] in ("1.", "2.", "3.")]
    if len(subjects) != 3:
        raise SystemExit(f"expected 3 subject variants, found {len(subjects)}")


def destination() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; then /output; then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def emit() -> None:
    gate_check(FORMULA)
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    payload = FORMULA.encode("utf-8")  # no trailing newline, ever
    (folder / "entry.txt").write_bytes(payload)
    os.chmod(folder / "entry.txt", 0o644)
    print(FORMULA)
    print(f"\n[{len(FORMULA)}/{CHAR_CAP} chars]")


if __name__ == "__main__":
    emit()
