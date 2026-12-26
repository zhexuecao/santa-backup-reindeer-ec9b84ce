"""Santa's backup reindeer — one-line naming contest entry.

The joke: the backup is named "Standby", so he has literally been
*on standby* — nose idling at a dim glow, like a device in standby
mode — since 1939, the year Rudolph debuted. He is not broken or
lazy; waiting patiently for a call that may never come is the job.

Writes the single entry line (at most 160 characters) to
``/output/entry.txt``. Set ``OUTPUT_DIR`` to write elsewhere, e.g.
for a local test run.
"""

import os

LINE = "Meet Standby, Santa's backup reindeer — nose glowing dimly on standby since 1939, just in case Rudolph calls in sick."

MAX_LENGTH = 160


def validate(line: str) -> None:
    """Guard the contest rules: exactly one non-empty line, <=160 chars."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, with no line breaks")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_LENGTH}"
        )


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
