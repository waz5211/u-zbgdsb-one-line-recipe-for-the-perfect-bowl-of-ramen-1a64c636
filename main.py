"""Write the one-line ramen recipe entry to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 200 characters:
one sentence, one line, no title and no explanation after it.
"""

import os

LINE = (
    "Whisk 2 tbsp soy, 1 tbsp miso, sesame oil and garlic in a warmed "
    "bowl, add 500ml hot chicken-shiitake stock and ramen cooked 30 "
    "seconds shy, top with a 6½-minute egg, scallion, nori and chilli crisp."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local run outside the sandbox: fall back to ./output/entry.txt.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
