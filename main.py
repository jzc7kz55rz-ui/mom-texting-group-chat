# Mom's first text, caps lock fully engaged.
"""Write the mom-texting line to the entry file."""

from os import makedirs
from os.path import join

ENTRY = "HI SWEETIE THIS IS MOM. I AM TEXTING. WHY IS MY VOICE IN THE GROUP CHAT. ALSO YOUR BROTHER OWES ME $20. LOVE MOM"
LIMIT = 120


def checked_entry():
    cleaned = ENTRY.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("mom text line is outside the gate")
    return cleaned


def destination():
    folder = "/output"
    try:
        makedirs(folder, exist_ok=True)
    except OSError:
        return "entry.txt"
    return join(folder, "entry.txt")


def main():
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_entry())
    return 0


raise SystemExit(main())
