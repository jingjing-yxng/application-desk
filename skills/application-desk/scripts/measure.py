"""Local estimates for one application field. Read its plain text from stdin."""
import argparse
from decimal import Decimal, ROUND_CEILING
import json
import sys


def measure(text, unit="words", limit=None, wpm=130):
    # Ignore a single terminal line ending added by a text editor or shell.
    if text.endswith("\r\n"):
        text = text[:-2]
    elif text.endswith("\n"):
        text = text[:-1]
    words = len(text.split())
    characters = len(text)
    if wpm <= 0:
        raise ValueError("wpm must be positive")
    if limit is not None and limit < 0:
        raise ValueError("limit cannot be negative")
    if not words:
        raise ValueError("provide the response text on stdin")
    seconds = (Decimal(words * 60) / Decimal(wpm)).quantize(
        Decimal("0.1"), rounding=ROUND_CEILING
    )
    result = dict(words=words, characters=characters, wpm=wpm,
                  estimated_seconds=float(seconds))
    value = {"words": words, "characters": characters, "seconds": seconds}[unit]
    if limit is not None:
        result.update(unit=unit, limit=limit, within_limit=value <= limit)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        "Whitespace words, Unicode characters including internal spaces, "
        "and speaking time without pauses rounded up to a tenth. "
        "The form's counter and actual recording are authoritative."
    ))
    parser.add_argument("--unit", choices=["words", "characters", "seconds"], default="words")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--wpm", type=int, default=130)
    args = parser.parse_args()
    try:
        result = measure(sys.stdin.read(), **vars(args))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result))
    return 0 if result.get("within_limit", True) else 1


if __name__ == "__main__":
    sys.exit(main())
