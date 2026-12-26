# rewuu-cli

A small command-line helper for [Rewuu Feedback Forms](https://rewuu.com) —
AI customer feedback software. It turns a form shortcode into its canonical
URL and into ready-to-paste embed snippets, and prints the product links.

No dependencies, no network access, no configuration.

## Install

```sh
conda install -c rewuu rewuu-cli
```

or, from this repository:

```sh
python -m pip install .
```

## Usage

```text
rewuu help
rewuu version
rewuu url <shortcode>
rewuu snippet <shortcode> [html|md|email]
rewuu info
```

### Examples

```sh
$ rewuu url post-purchase-feedback
https://rewuu.com/f/post-purchase-feedback

$ rewuu snippet post-purchase-feedback md
[Share your feedback](https://rewuu.com/f/post-purchase-feedback)

$ rewuu snippet post-purchase-feedback html
<a href="https://rewuu.com/f/post-purchase-feedback" target="_blank" rel="noopener">Share your feedback</a>

$ rewuu info
Rewuu Feedback Forms - AI customer feedback software
Homepage: https://rewuu.com
Documentation: https://rewuu.com/help
Source: https://github.com/madashti23/rewuu-conda-pkg
Version: 0.1.0
```

Shortcodes are normalised before use: surrounding whitespace is trimmed,
letters are lowercased, and spaces or underscores become hyphens; repeated
hyphens collapse. A shortcode may contain `a-z`, `0-9` and `-`, up to 64
characters, and must start and end with a letter or digit.

## Package

This repository also contains a conda recipe (`recipe/meta.yaml`):

```sh
conda build recipe
```

The recipe builds a `noarch: python` package whose metadata points at
<https://rewuu.com>.

## Links

- Homepage: https://rewuu.com
- Documentation: https://rewuu.com/help
- Source: https://github.com/madashti23/rewuu-conda-pkg

## License

MIT — see [LICENSE](LICENSE).
