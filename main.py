"""Write the one-line ramen recipe entry to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 200 characters:
one sentence, one line, no title and no explanation after it.
"""

import os

# Gate limits, named so the validation below reads as the spec it enforces.
MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

LINE = (
    "Whisk 2 tbsp soy, 1 tbsp miso, sesame oil and garlic in a warmed "
    "bowl, add 500ml hot chicken-shiitake stock and ramen cooked 30 "
    "seconds shy, top with a 6½-minute egg, scallion, nori and chilli crisp."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise if it would fail the gate.

    Explicit checks (not asserts, which ``python -O`` would strip):
    the entry must be a single line with no surrounding whitespace,
    and its character count -- not byte count, so the two-byte
    ``½`` counts once -- must lie within [MIN_CHARS, MAX_CHARS].
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
        )
    return line


def write_entry(line: str, directory: str) -> str:
    """Write ``line`` verbatim (no added newline) and return its path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return path


def main() -> None:
    line = validate(LINE)
    try:
        write_entry(line, OUTPUT_DIR)
    except OSError:
        # Local run outside the sandbox: fall back to ./output/entry.txt.
        write_entry(line, "output")
    print(line)


if __name__ == "__main__":
    main()
