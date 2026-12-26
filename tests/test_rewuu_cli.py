import subprocess
import sys

import pytest

from rewuu_cli import (
    DOCS_URL,
    FORM_BASE_URL,
    HOME_URL,
    REPO_URL,
    VERSION,
    InvalidShortcode,
    form_url,
    info_text,
    normalize_shortcode,
    snippet,
)
from rewuu_cli.cli import main


def test_constants():
    assert HOME_URL == "https://rewuu.com"
    assert DOCS_URL == "https://rewuu.com/help"
    assert REPO_URL == "https://github.com/madashti23/rewuu-conda-pkg"
    assert FORM_BASE_URL == "https://rewuu.com/f/"
    assert VERSION == "0.1.0"


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("post-purchase-feedback", "post-purchase-feedback"),
        ("  My_Form 1 ", "my-form-1"),
        ("A__B", "a-b"),
        ("--hello--", "hello"),
    ],
)
def test_normalize_shortcode(raw, expected):
    assert normalize_shortcode(raw) == expected


def test_normalize_non_string():
    with pytest.raises(InvalidShortcode):
        normalize_shortcode(123)  # type: ignore[arg-type]


@pytest.mark.parametrize("raw", ["", "   ", "-", "bad!char", "x" * 65])
def test_invalid_shortcode(raw):
    with pytest.raises(InvalidShortcode):
        form_url(raw)


def test_form_url():
    assert form_url("post-purchase-feedback") == (
        "https://rewuu.com/f/post-purchase-feedback"
    )


def test_snippet_html():
    assert snippet("demo", "html") == (
        '<a href="https://rewuu.com/f/demo" target="_blank" '
        'rel="noopener">Share your feedback</a>'
    )


def test_snippet_md():
    assert snippet("demo", "md") == (
        "[Share your feedback](https://rewuu.com/f/demo)"
    )
    assert snippet("demo", "markdown") == (
        "[Share your feedback](https://rewuu.com/f/demo)"
    )


def test_snippet_email():
    assert snippet("demo", "email") == (
        'Share your feedback: <a href="https://rewuu.com/f/demo">'
        "https://rewuu.com/f/demo</a>"
    )


def test_snippet_unknown_style():
    with pytest.raises(ValueError):
        snippet("demo", "pdf")


def test_info_text():
    text = info_text()
    assert "Rewuu Feedback Forms - AI customer feedback software" in text
    assert "Homepage: https://rewuu.com" in text
    assert "Documentation: https://rewuu.com/help" in text
    assert "Source: https://github.com/madashti23/rewuu-conda-pkg" in text
    assert "Version: 0.1.0" in text


def test_cli_url(capsys):
    assert main(["url", "post-purchase-feedback"]) == 0
    assert capsys.readouterr().out.strip() == (
        "https://rewuu.com/f/post-purchase-feedback"
    )


def test_cli_snippet(capsys):
    assert main(["snippet", "demo", "md"]) == 0
    assert capsys.readouterr().out.strip() == (
        "[Share your feedback](https://rewuu.com/f/demo)"
    )


def test_cli_info(capsys):
    assert main(["info"]) == 0
    assert "Rewuu Feedback Forms - AI customer feedback software" in (
        capsys.readouterr().out
    )


def test_cli_version(capsys):
    assert main(["version"]) == 0
    assert capsys.readouterr().out.strip() == "rewuu-cli 0.1.0"


def test_cli_help(capsys):
    assert main(["help"]) == 0
    assert "Usage:" in capsys.readouterr().out


def test_cli_errors(capsys):
    assert main(["url"]) == 2
    assert main(["url", "bad!char"]) == 2
    assert main(["bogus"]) == 2
    assert "unknown command" in capsys.readouterr().err


def test_module_entrypoint():
    result = subprocess.run(
        [sys.executable, "-m", "rewuu_cli", "url", "demo"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "https://rewuu.com/f/demo"
