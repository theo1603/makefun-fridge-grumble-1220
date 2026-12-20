#!/usr/bin/env python3
"""Write the fridge's 2 AM complaint to the entry file."""

from pathlib import Path

LINE = (
    "2 AM, six years into guarding that mystery sauce, you sniff it, "
    "shrug, and reshelve it like a library book."
)


def write_entry() -> Path:
    # Fixed bytes keep the output identical on every run and platform.
    content = (LINE + "\n").encode("utf-8")
    for output_dir in (Path("/output"), Path("output")):
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            entry_path = output_dir / "entry.txt"
            entry_path.write_bytes(content)
            return entry_path
        except OSError:
            continue
    raise OSError("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()
