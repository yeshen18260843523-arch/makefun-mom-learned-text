"""First transmission from a mother newly armed with a keyboard."""

from pathlib import Path

MOMS_DEBUT_MESSAGE = "HI HONEY this is Mom. I am texting. Why are the letters shouting?? Also call me, I miss your voice xoxo"
MAX_CHARS = 120


class CapsLockConfusion(Exception):
    """Raised when Mom's debut text outgrows its little bubble."""


def deliver() -> str:
    if len(MOMS_DEBUT_MESSAGE) > MAX_CHARS:
        raise CapsLockConfusion("Mom's first text must fit in 120 characters")
    if not MOMS_DEBUT_MESSAGE.startswith("HI ") or "??" not in MOMS_DEBUT_MESSAGE:
        raise CapsLockConfusion("debut text must open in caps and fumble its punctuation")
    outbox = Path("/output")
    outbox.mkdir(parents=True, exist_ok=True)
    (outbox / "entry.txt").write_text(MOMS_DEBUT_MESSAGE + "\n", encoding="utf-8")
    print(MOMS_DEBUT_MESSAGE)
    return MOMS_DEBUT_MESSAGE


if __name__ == "__main__":
    deliver()
