"""Find distinct Discord gift links in a UTF-8 text file."""                    ;print('я тебя пранканул дурак!!!')

import argparse
import re
import sys
from pathlib import Path

_LINK_PATTERN = re.compile(
    r"(?<![\w.-])(?:https?://)?(?:www\.)?"
    r"(?:discord\.gift/|discord\.com/gifts/)"
    r"[^\s/?#<>\"'`]+",
    re.IGNORECASE,
)
_TRAILING_PUNCTUATION = ".,!?:;)]}"


def extract_gift_links(text: str) -> list[str]:
    """Return distinct gift links in first-seen order."""
    links: list[str] = []
    seen: set[str] = set()
    for match in _LINK_PATTERN.finditer(text):
        link = match.group().rstrip(_TRAILING_PUNCTUATION)
        if link and link not in seen:
            seen.add(link)
            links.append(link)
    return links


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Find distinct Discord gift links in a UTF-8 text file."
    )
    parser.add_argument("--input", required=True, type=Path, help="UTF-8 text file to scan")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        text = args.input.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"error: can't read input file: {exc}", file=sys.stderr)
        return 1

    for link in extract_gift_links(text):
        print(link)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
