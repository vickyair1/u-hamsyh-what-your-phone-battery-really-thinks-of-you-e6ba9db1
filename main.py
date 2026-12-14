"""Emit the battery's verdict at three percent."""

from pathlib import Path
import sys

VERDICT = (
    'You Googled "how to sleep better" at 2 a.m. instead of sleeping '
    "— I'm at 3%, and so are you."
)


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(VERDICT, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
