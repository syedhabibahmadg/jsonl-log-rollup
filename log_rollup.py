"""Summarize severity counts from a JSON Lines log stream."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

LEVELS = {"TRACE", "DEBUG", "INFO", "WARN", "ERROR", "FATAL"}


def rollup(lines):
    counts = Counter()
    invalid = 0
    for line in lines:
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except (ValueError, RecursionError):
            invalid += 1
            continue
        level = event.get("level") if isinstance(event, dict) else None
        level = level.strip().upper() if isinstance(level, str) else ""
        if level == "WARNING":
            level = "WARN"
        counts[level if level in LEVELS else "UNKNOWN"] += 1
    return {"levels": dict(sorted(counts.items())), "invalid_lines": invalid}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 log file or - for stdin")
    parser.add_argument("--strict", action="store_true", help="exit 1 on malformed JSON")
    args = parser.parse_args()
    try:
        if args.file == "-":
            report = rollup(sys.stdin)
        else:
            with Path(args.file).open(encoding="utf-8-sig") as lines:
                report = rollup(lines)
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"log_rollup: {error}\n")
    print(json.dumps(report, indent=2))
    return int(args.strict and report["invalid_lines"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
