"""Sell Sunscreen to a Vampire - @syukuran entry.

Angle: occupational irony. The vampire is not at the beach or a wedding;
rent is due and his job is selling solar panels door to door at noon,
so sunscreen is what lets him finish the pitch instead of becoming it.
Fixer revision: gate and readback stay explicit below.
"""

from pathlib import Path

PITCH = (
    "Vampire, buy SPF 100 sunscreen: rent is due, you sell solar panels "
    "door to door at noon, and 'sunlight pays for itself' lands poorly "
    "from a man on fire."
)


def validate(pitch: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-199 chars, not blank, one line."""
    if not 1 <= len(pitch) <= 199:
        raise ValueError(f"pitch must be 1-199 characters, got {len(pitch)}")
    if not pitch.strip():
        raise ValueError("pitch must not be only white space")
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")
    pitch.encode("utf-8")


def main() -> None:
    validate(PITCH)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(PITCH.encode("utf-8"))
    if out.read_bytes() != PITCH.encode("utf-8"):
        raise ValueError("entry.txt bytes differ from the pitch")
    print(f"wrote {out} ({len(PITCH)} chars)")


if __name__ == "__main__":
    main()
