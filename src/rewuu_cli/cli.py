"""Command-line interface for ``rewuu-cli``."""

from __future__ import annotations

import sys

from . import (
    DOCS_URL,
    HOME_URL,
    VERSION,
    InvalidShortcode,
    info_text,
    form_url,
    snippet,
)

HELP_TEXT = """rewuu - command-line helper for Rewuu Feedback Forms

Usage:
  rewuu url <shortcode>
  rewuu snippet <shortcode> [html|md|email]
  rewuu info
  rewuu version
  rewuu help

Examples:
  rewuu url post-purchase-feedback
  rewuu snippet post-purchase-feedback md
  rewuu info

Homepage: https://rewuu.com    Documentation: https://rewuu.com/help
"""


def _usage_error(message: str) -> int:
    sys.stderr.write("rewuu: %s\n" % message)
    return 2


def main(argv: list[str] | None = None) -> int:
    """Entry point for the ``rewuu`` console script."""
    args = list(sys.argv[1:] if argv is None else argv)

    if not args or args[0] in ("help", "-h", "--help"):
        sys.stdout.write(HELP_TEXT)
        return 0

    command = args[0].lower()

    if command in ("version", "--version", "-V"):
        sys.stdout.write("rewuu-cli %s\n" % VERSION)
        return 0

    if command == "info":
        sys.stdout.write(info_text() + "\n")
        return 0

    if command == "url":
        if len(args) != 2:
            return _usage_error("usage: rewuu url <shortcode>")
        try:
            sys.stdout.write(form_url(args[1]) + "\n")
        except InvalidShortcode as exc:
            return _usage_error(str(exc))
        return 0

    if command == "snippet":
        if len(args) not in (2, 3):
            return _usage_error("usage: rewuu snippet <shortcode> [html|md|email]")
        style = args[2] if len(args) == 3 else "html"
        try:
            sys.stdout.write(snippet(args[1], style) + "\n")
        except (InvalidShortcode, ValueError) as exc:
            return _usage_error(str(exc))
        return 0

    return _usage_error("unknown command: %s (try 'rewuu help')" % args[0])


if __name__ == "__main__":
    raise SystemExit(main())
