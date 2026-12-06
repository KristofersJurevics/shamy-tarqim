"""Command line entry point.

    shamy-tarqim "مرحبا , كيف حالك ?"     fix the punctuation and the spacing
    shamy-tarqim --check "مرحبا ,كيف"      report the problems, exit 1 if there are any
    shamy-tarqim --to-latin "مرحبا، بكم"   Arabic marks to ASCII
    shamy-tarqim --mirror "(نص)"           mirror the brackets for the other direction
"""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__, fix, fix_spacing, mirror, problems, to_arabic, to_latin


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="shamy_tarqim",
        description="Convert Arabic punctuation and tidy the spacing around it.",
    )
    parser.add_argument("text", nargs="*", help="text to work on; reads standard input when empty")
    parser.add_argument("--check", action="store_true", help="report problems instead of fixing them")
    parser.add_argument("--json", action="store_true", help="with --check, print the findings as JSON")
    parser.add_argument("--to-latin", action="store_true", help="write the Arabic marks as ASCII")
    parser.add_argument("--to-arabic", action="store_true", help="write the ASCII marks as Arabic, everywhere")
    parser.add_argument("--spacing-only", action="store_true", help="tidy the spaces and change no mark")
    parser.add_argument("--mirror", action="store_true", help="mirror the brackets for the other direction")
    parser.add_argument("--version", action="version", version="shamy-tarqim " + __version__)
    args = parser.parse_args(argv)

    text = " ".join(args.text) if args.text else sys.stdin.read()
    if not text.strip():
        parser.error("nothing to work on: pass text or pipe it in")

    if args.check:
        found = problems(text)
        if args.json:
            sys.stdout.write(json.dumps(found, ensure_ascii=False, indent=2) + "\n")
        else:
            for item in found:
                sys.stdout.write("%d: %s: %s\n" % (item["index"], item["code"], item["message"]))
        return 1 if found else 0

    if args.mirror:
        result = mirror(text)
    elif args.to_latin:
        result = to_latin(text)
    elif args.to_arabic:
        result = to_arabic(text, require_arabic=False)
    elif args.spacing_only:
        result = fix_spacing(text)
    else:
        result = fix(text)

    sys.stdout.write(result if result.endswith("\n") else result + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
