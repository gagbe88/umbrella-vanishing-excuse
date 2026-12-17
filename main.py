"""make.fun entry: the excuse an umbrella gave for vanishing in the rain.

Writes the single line to /output/entry.txt, falling back to output/entry.txt
when the absolute path cannot be created or written.
"""

from pathlib import Path

ENTRY = (
    "Vanish? Please. I was drafted at short notice to shield a snail parade "
    "crossing the sidewalk, and I take that duty seriously. They gave me a "
    "medal made of wet leaf. I regret nothing."
)
MAX_CHARS = 280


def candidate_dirs():
    yield Path("/output")
    yield Path("output")


def write_entry(text):
    last_error = None
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(text, encoding="utf-8")
            if target.read_text(encoding="utf-8") == text:
                return target
            last_error = OSError(f"readback mismatch at {target}")
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry: {last_error}")


def main():
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} characters, cap is {MAX_CHARS}")
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)} / {MAX_CHARS}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
