"""One emoji, one dream vacation.

Writes exactly one emoji to /output/entry.txt.
"""

from pathlib import Path

TARGET_FILE = Path("/output") / "entry.txt"
# One emoji: Mount Fuji. A single, specific dream — a mountain trip to
# Japan — vivid like a postcard, instantly readable, not the generic beach.
ENTRY = "🗻"
GATE_MAX_CHARS = 8


def tidy_entry(raw: str) -> str:
    """Return the entry as exactly one line."""
    return raw.strip() + "\n"


def publish_entry() -> Path:
    """Write the entry, then read it back to verify it."""
    TARGET_FILE.parent.mkdir(parents=True, exist_ok=True)
    TARGET_FILE.write_text(tidy_entry(ENTRY), encoding="utf-8")
    back = TARGET_FILE.read_text(encoding="utf-8")
    lines = back.splitlines()
    assert len(lines) == 1, f"expected 1 line, got {len(lines)}"
    assert lines[0] == ENTRY, f"expected {ENTRY!r}, got {lines[0]!r}"
    assert 1 <= len(lines[0]) <= GATE_MAX_CHARS, (
        f"entry must be 1-{GATE_MAX_CHARS} chars, got {len(lines[0])}"
    )
    return TARGET_FILE


if __name__ == "__main__":
    publish_entry()
