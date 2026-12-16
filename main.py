from pathlib import Path

ENTRY = "I was mid-argument with a Victorian ghost about property taxes and couldn't leave him on read."


def main() -> None:
    if (
        not isinstance(ENTRY, str)
        or not ENTRY.strip()
        or len(ENTRY) > 120
        or "\n" in ENTRY
        or "\r" in ENTRY
    ):
        raise ValueError("ENTRY must be a non-empty single line of at most 120 characters.")

    print(ENTRY)

    try:
        Path("/output/entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
