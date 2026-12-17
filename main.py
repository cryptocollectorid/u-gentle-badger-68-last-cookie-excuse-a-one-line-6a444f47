"""Write the last-cookie excuse entry."""
import os
from pathlib import Path

ENTRY = (
    "I ate the last Christmas cookie to save it from loneliness; "
    "it was already crumbling under the pressure."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
