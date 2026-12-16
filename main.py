"""Snooze excuse one-liner entry."""

from pathlib import Path

ENTRY = "My mattress filed a restraining order against the floor and won temporary custody."


def validate(text: str) -> str:
    """Ensure the entry is a trimmed, non-empty single line within 120 characters."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if len(text) > 120:
        raise ValueError(f"Entry exceeds 120 characters ({len(text)}).")
    return text


def main() -> None:
    entry = validate(ENTRY)
    print(entry)
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
