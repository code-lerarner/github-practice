"""A tiny tag parser used for the GitHub practice repo."""

import sys

DEFAULT_TEXT = "vue, react, svelte"


def parse_tags(text):
    """Split a comma separated string into a list of non-empty tags."""
    parts = text.split(",")
    return [p.strip() for p in parts if p.strip()]


def main():
    text = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_TEXT
    print(", ".join(parse_tags(text)))


if __name__ == "__main__":
    main()
