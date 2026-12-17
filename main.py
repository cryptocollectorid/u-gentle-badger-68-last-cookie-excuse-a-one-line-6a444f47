"""Write the last-cookie excuse entry.

The joke leans on rescue rather than appetite: the narrator claims the
final cookie was spared a lonely, crumbling fate by being eaten at once.
A single trailing newline keeps the saved confession tidy for readers
who open entry.txt in a plain terminal editor.
"""
import os
from pathlib import Path

ENTRY = (
    "I ate the last Christmas cookie to save it from loneliness; "
    "it was already crumbling under the pressure."
)

COOKIE_EXCUSE_CHAR_LIMIT = 120


def guard_the_cookie_tin(candidate: str) -> str:
    """Reject an excuse that spills past one line or the tin's rim."""
    tidied_excuse = candidate.strip()
    if not tidied_excuse:
        raise ValueError("cookie excuse vanished before anyone could blame the crumbs")
    if "\n" in tidied_excuse or "\r" in tidied_excuse:
        raise ValueError("cookie excuse must confess on exactly one line, not two")
    crumb_count = len(tidied_excuse)
    if crumb_count > COOKIE_EXCUSE_CHAR_LIMIT:
        raise ValueError(
            f"cookie excuse stretches to {crumb_count} chars, "
            f"past the {COOKIE_EXCUSE_CHAR_LIMIT}-char lid of the tin"
        )
    return tidied_excuse


def main() -> None:
    checked_excuse = guard_the_cookie_tin(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    rendered_excuse = checked_excuse + "\n"
    (out_dir / "entry.txt").write_text(rendered_excuse, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
