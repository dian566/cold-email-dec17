"""Cold-email subject line formula entry for make.fun.

Writes one reusable fill-in formula plus one filled example
(28 words total, under the 40-word cap) to /output/entry.txt.
"""

import os

ENTRY = (
    "Formula: [Name] \u2014 [specific leak] at [Company]; "
    "[peer] plugged it for [metric]. "
    "Example: Priya \u2014 41% of Acme trials never activate; "
    "Linear lifted activation 23% in a month."
)


def validate(entry: str) -> None:
    """Gate checks: 1-280 chars, one line, under 40 words, formula+example."""
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(entry)}")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(entry.split()) >= 40:
        raise ValueError(f"entry must be under 40 words, got {len(entry.split())}")
    for marker in ("Formula:", "[Name]", "[Company]", "Example:"):
        if marker not in entry:
            raise ValueError(f"entry missing required marker {marker!r}")
    entry.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
