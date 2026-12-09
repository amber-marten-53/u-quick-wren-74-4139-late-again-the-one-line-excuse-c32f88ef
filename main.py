# Built in a fresh post-anchor session.

from pathlib import Path

LINE = "Sorry I'm late — my toddler hid my shoes and then helped me look by wearing them."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not LINE.strip():
        raise SystemExit("refusing to write a blank line")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line must be 1..140 characters, got {len(LINE)}")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars, {len(LINE.split())} words to {OUTPUT}")


if __name__ == "__main__":
    main()
