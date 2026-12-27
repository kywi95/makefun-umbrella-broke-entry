#!/usr/bin/env python3
"""Write the one-sentence Umbrella Broke entry for make.fun."""

from pathlib import Path

ENTRY = (
    "I survived 100 drizzles, but the 8:04 storm gust snapped my rib "
    "and flipped me into a puddle, so your meeting can drown without me."
)


def main() -> None:
    # Keep the entry to the brief: one sentence, comfortably under 200 chars.
    assert 0 < len(ENTRY) < 160
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert "!" not in ENTRY and "?" not in ENTRY

    primary = Path("/output/entry.txt")
    primary_ok = False
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        primary_ok = True
    except OSError:
        pass

    # Also write a local copy so a clean-folder run can be read back;
    # if /output already succeeded, a read-only cwd must not fail the run.
    fallback = Path("./output/entry.txt")
    try:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        if not primary_ok:
            raise


if __name__ == "__main__":
    main()
