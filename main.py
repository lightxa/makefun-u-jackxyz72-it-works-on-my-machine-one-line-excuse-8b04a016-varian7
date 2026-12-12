"""One-line excuse entry: daylight saving exists only on the dev laptop."""

from pathlib import Path

LINE = (
    "It works on my machine; my laptop alone observes daylight saving, "
    "so at 2:00 a.m. production ran the billing job twice, skipped it "
    "once, and finance watched me get paged for all three."
)

MAX_CHARACTERS = 200


def validate(line: str) -> str:
    """Return the line unchanged after asserting the competition caps."""
    assert line == line.strip(), "line must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARACTERS, "entry must be 1 to 200 characters"
    assert line.strip(), "entry must not be only whitespace"
    return line


def write_entry(line: str) -> Path:
    """Write the entry to the harness path, falling back to a local path."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry to /output/entry.txt or output/entry.txt")


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
