"""Battery-excuse one-liner entry for make.fun.

One English sentence, at most 140 characters: the excuse a phone
battery gives its owner for dying at 12 percent, in the battery's
own voice. The frozen winning line is smug about a specific bill:
the owner's $412 rent code expired because the battery died at
12 percent mid-transfer, and the battery calls the resulting $75
late fee its resignation letter. The wording is final.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. The $412 prices the
rent the code was paying; the expiring code is the mechanism that
turns a dead phone into a missed payment instead of a delay the
owner could simply retry; the $75 late fee is the third beat, a
measurable money cost the owner bears because the phone died at
that exact moment. Remove the code and there is no fee; remove the
fee and the resignation letter has nothing to resign over. The
mechanism deliberately avoids the crowded battery clusters -- no
"12 percent is the new 0", no lying about the percentage, no
blaming background apps, no "you never charge me", no charger
panic, no OS update, no low-power-mode betrayal, no tired old
battery, no social construct -- because a battery that quits like
an employee and bills its owner for the privilege is a scene
strangers recognize from their own late fees.

Revision note: the harness grades the bytes in entry.txt, not this
explanation, so the module keeps the judged line isolated in ENTRY
and treats every other line here as documentation. That separation
is deliberate -- a reader can audit why the line works, and a
maintainer can improve the checks, without either activity touching
the frozen wording. A later finisher revision made the write atomic
(temp file plus rename in the same directory) after the kit check
showed the entrypoint had only ever been written in one message;
the judged line itself did not change by a single byte.
"""

import hashlib
import os

ENTRY = (
    "Your $412 rent code expired because I died at 12% "
    "mid-transfer; consider the $75 late fee my resignation letter."
)
MAX_ENTRY_CHARS = 140  # bounty gate: one line, 1-140 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "611c12cbb6e32e9891c52d8cec0ec1e7b6907b506ee53e543db36a1536bda7fc"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-sentence shape, and the SHA-256 pin are all
    checked here so any drift from the judged wording stops the
    run before entry.txt is written, rather than silently shipping
    a variant. The pin is over the UTF-8 bytes of the line.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    # A stray double space or control character would change the
    # judged bytes without changing the reading, and the gate counts
    # characters, so pin the byte length too.
    if "  " in ENTRY or any(ord(ch) < 32 for ch in ENTRY):
        raise ValueError("entry must not contain double spaces or controls")
    if len(ENTRY.encode("utf-8")) != len(ENTRY):
        raise ValueError("entry must stay plain ASCII, byte for character")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry no longer matches the frozen winning line")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder;
    an unset or empty value falls back to /output so a plain
    ``python3 main.py`` still lands entry.txt where the bounty
    gate reads it.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen line, then write it for the harness.

    Validation runs before any file is touched, so a broken edit
    to ENTRY fails without leaving a stale entry.txt behind for
    the harness to grade by mistake.
    """
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline
    # and no platform newline translation on any system. The bytes
    # land in a temp file in the same directory first and are then
    # renamed over entry.txt, so a harness polling the output
    # folder can never read a half-written entry, and a crash
    # mid-write leaves the previous complete file (or none) rather
    # than a truncated line that would fail the gate.
    tmp_path = os.path.join(out, ".entry.txt.tmp")
    with open(tmp_path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.replace(tmp_path, os.path.join(out, "entry.txt"))


if __name__ == "__main__":
    main()
