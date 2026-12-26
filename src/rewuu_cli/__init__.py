"""Small, dependency-free helpers behind the ``rewuu-cli`` command line tool.

The package turns a Rewuu Feedback Forms shortcode into its canonical form URL
and into ready-to-paste embed snippets, and reports the product's public links.
It performs no network access.
"""

from __future__ import annotations

import re

__all__ = [
    "FORM_BASE_URL",
    "HOME_URL",
    "DOCS_URL",
    "REPO_URL",
    "VERSION",
    "MAX_SHORTCODE_LEN",
    "InvalidShortcode",
    "normalize_shortcode",
    "form_url",
    "snippet",
    "info_text",
]

#: Base URL for every Rewuu Feedback Forms form.
FORM_BASE_URL = "https://rewuu.com/f/"
#: Main product site.
HOME_URL = "https://rewuu.com"
#: Documentation site.
DOCS_URL = "https://rewuu.com/help"
#: Source repository.
REPO_URL = "https://github.com/madashti23/rewuu-conda-pkg"
#: Version of the command-line helper.
VERSION = "0.1.0"

#: Longest shortcode accepted by :func:`normalize_shortcode`.
MAX_SHORTCODE_LEN = 64

_ALLOWED = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")


class InvalidShortcode(ValueError):
    """Raised when a shortcode cannot be used."""


def normalize_shortcode(value: str) -> str:
    """Normalise a user-supplied shortcode.

    Surrounding whitespace is trimmed, letters are lowercased, and spaces,
    tabs and underscores become hyphens. Repeated hyphens collapse to one and
    leading/trailing hyphens are removed.
    """
    if not isinstance(value, str):
        raise InvalidShortcode("shortcode must be a string")
    out: list[str] = []
    last_dash = False
    for ch in value.strip():
        mapped = "-" if ch in " \t\n\r_" else ch.lower()
        if mapped == "-":
            if last_dash:
                continue
            last_dash = True
        else:
            last_dash = False
        out.append(mapped)
    return "".join(out).strip("-")


def validate_shortcode(value: str) -> str:
    """Return the normalised shortcode or raise :class:`InvalidShortcode`."""
    code = normalize_shortcode(value)
    if not code:
        raise InvalidShortcode("shortcode is empty")
    if len(code) > MAX_SHORTCODE_LEN:
        raise InvalidShortcode(
            "shortcode is longer than %d characters" % MAX_SHORTCODE_LEN
        )
    bad = [ch for ch in code if ch not in "abcdefghijklmnopqrstuvwxyz0123456789-"]
    if bad:
        raise InvalidShortcode(
            "shortcode contains an unsupported character: %r" % bad[0]
        )
    if not _ALLOWED.match(code):
        raise InvalidShortcode("shortcode must start and end with a letter or digit")
    return code


def form_url(shortcode: str) -> str:
    """Return the canonical public form URL for a shortcode."""
    return FORM_BASE_URL + validate_shortcode(shortcode)


def snippet(shortcode: str, style: str = "html") -> str:
    """Return a ready-to-paste embed snippet for a shortcode.

    ``style`` is one of ``html``, ``md`` or ``email``.
    """
    url = form_url(shortcode)
    kind = style.strip().lower()
    if kind in ("html", "markdown", "md"):
        if kind == "html":
            return (
                '<a href="%s" target="_blank" rel="noopener">'
                "Share your feedback</a>" % url
            )
        return "[Share your feedback](%s)" % url
    if kind == "email":
        return 'Share your feedback: <a href="%s">%s</a>' % (url, url)
    raise ValueError("unknown snippet style: %s (use html, md or email)" % style)


def info_text() -> str:
    """Return the product info block printed by ``rewuu info``."""
    return "\n".join(
        [
            "Rewuu Feedback Forms - AI customer feedback software",
            "Homepage: %s" % HOME_URL,
            "Documentation: %s" % DOCS_URL,
            "Source: %s" % REPO_URL,
            "Version: %s" % VERSION,
        ]
    )
