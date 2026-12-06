"""Entry for make.fun bounty u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.

Writes the one-line excuse to entry.txt in the harness output directory.
"""

import os

LINE = (
    "Good news \u2014 the test database is fine! asdf, test123 and "
    "admin123 are safe. Production's real users are a separate conversation."
)


def check_gate(text: str) -> None:
    """Fail loudly if the line ever drifts outside the sealed gate."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only white space")
    text.encode("utf-8")


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
