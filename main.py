"""Indonesia in One Line (make.fun).

Writes one line promoting Indonesia to /output/entry.txt, falling back
to ./entry.txt when /output is not writable. The gate accepts UTF-8
text of 1 to 280 characters that is not only whitespace.
"""

import os

ENTRY = (
    "Stand barefoot at sunrise on Indonesia's warm black volcanic sand, "
    "breathe clove and salt air, and eat grilled fish a fisherman hands "
    "you straight off his fire. Come hungry."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert text, "entry must not be only whitespace"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    text.encode("utf-8")  # gate requires UTF-8 text

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(text)
    print(f"length: {len(text)} characters")
    print(f"written to: {out_path}")


if __name__ == "__main__":
    main()
