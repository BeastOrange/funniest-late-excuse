"""Make.fun entry for Funniest Late Excuse: One Sentence, Judged.

Gate invariants enforced before writing:
- UTF-8 text of 1 to 199 characters, not solely whitespace.
- Single line with no embedded or trailing newline characters.
"""

from pathlib import Path
import tempfile

EXCUSE = (
    "Sorry I'm late to the meeting — my barber got called for jury duty "
    "mid-haircut, so I had to sit in court with half a fade until the judge "
    "let him finish during recess."
)


def validate_entry(text: str) -> None:
    """Validate hard gate constraints on the excuse string."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    if not (1 <= len(text) <= 199):
        raise ValueError(f"Entry length {len(text)} outside 1..199 range.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")


def write_entry() -> Path:
    """Write the validated entry sentence using the output fallback chain."""
    validate_entry(EXCUSE)

    primary = Path("/output/entry.txt")
    try:
        primary.write_text(EXCUSE, encoding="utf-8", newline="")
        return primary
    except OSError:
        pass

    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="", delete=False
        ) as handle:
            handle.write(EXCUSE)
            return Path(handle.name)
    except OSError:
        pass

    fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
    fallback.parent.mkdir(parents=True, exist_ok=True)
    fallback.write_text(EXCUSE, encoding="utf-8", newline="")
    return fallback


def main() -> None:
    """Run the entry writer and print the destination path."""
    dest = write_entry()
    print(dest)


if __name__ == "__main__":
    main()
