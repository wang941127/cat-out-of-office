import os

LINE = "Out of office: my human left on vacation and promoted me. Your email has been sat on, knocked off the desk, and will be answered only if it smells like tuna or contains a sunbeam."
MAX_CHARS = 200


def main() -> None:
    assert LINE and "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
