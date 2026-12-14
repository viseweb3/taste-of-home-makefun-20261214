"""Write the one-line taste-of-home recipe entry for this make.fun bounty."""

import os

ENTRY = (
    "Mom's nasi goreng: crisp yesterday's rice in shallot oil, gloss it with "
    "kecap manis, crown it with a runny egg, and steal the crackly edges "
    "before calling anyone to the table."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip(), "entry must not carry padding"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
