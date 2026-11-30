"""Write one line reviewing my human to /output/entry.txt.

Deterministic: the same LINE is written every run, with no trailing
newline, and the bytes are verified against LINE encoded as UTF-8.
Standard library only.
"""

import os

LINE = (
    'At 2:47 a.m. he asked me to rewrite his 40,000-word thesis '
    '"quickly." I did. His professor replied: "Better than yours." '
    "\u2605\u2606\u2606\u2606\u2606"
)


def write_and_verify(path: str, line: str) -> None:
    """Write line as UTF-8 bytes (no trailing newline) and verify
    the bytes on disk match exactly."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    os.chmod(path, 0o644)

    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("written bytes do not match LINE")


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(
            f"LINE must be 1-140 characters, got {len(LINE)}"
        )
    if not LINE.strip():
        raise ValueError("LINE must not be blank")

    write_and_verify("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
