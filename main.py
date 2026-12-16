from pathlib import Path

MAX_LENGTH = 120
ENTRY = "I hit snooze once and accidentally fast-traveled to noon."


def validate(entry: str) -> str:
    """Ensure the entry is a non-empty single line of at most MAX_LENGTH characters."""
    if (
        not isinstance(entry, str)
        or not entry.strip()
        or len(entry) > MAX_LENGTH
        or "\n" in entry
        or "\r" in entry
    ):
        raise ValueError(f"ENTRY must be a non-empty single line of at most {MAX_LENGTH} characters.")
    return entry


def main() -> None:
    line = validate(ENTRY)
    print(line)

    try:
        Path("/output/entry.txt").write_text(f"{line}\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
