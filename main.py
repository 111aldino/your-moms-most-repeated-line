"""Your Mom's Most Repeated Line — entry program.

Writes one line to /output/entry.txt: the sentence my mom has repeated
ten thousand times, word for word the way she says it, at the moment of
leaving the house — rice still warm in the magic com, side dishes on the
table, eat first before going out on an empty stomach.
"""

from pathlib import Path

LINE = "Nasi masih di magic com, lauknya di meja \u2014 makan dulu sebelum keluar, jangan perut kosong."


def main() -> None:
    # Gate: the entry must be 1-200 characters and not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    # Round-trip check: what landed on disk must be byte-identical.
    assert out.read_text(encoding="utf-8") == LINE + "\n", "round-trip mismatch"


if __name__ == "__main__":
    main()
