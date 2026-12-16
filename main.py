#!/usr/bin/env python3
"""Write one 3 A.M. cat text to /output/entry.txt."""

LINE = "3am: your new partner called me 'little man.' i've moved his shoes to the exit. that's his induction pack."


def validate(line: str) -> str:
    """Gate: exactly one line, 1-120 characters, no padding."""
    cleaned = line.strip()
    assert cleaned == line, "line must not have surrounding whitespace"
    assert 1 <= len(cleaned) <= 120, f"length {len(cleaned)} outside 1-120"
    assert "\n" not in cleaned and "\r" not in cleaned, "must be a single line"
    return cleaned


def main() -> None:
    line = validate(LINE)
    import os
    os.makedirs("/output", exist_ok=True)
    # The joke: a specific insult ("little man"), a concrete retaliation
    # (shoes relocated to the exit), then the second twist -- framing an
    # eviction as a polite HR "induction pack". Dry, entitled, human.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars]")


if __name__ == "__main__":
    main()
