import os

ENTRY = "I've been at 0% since lunch. The 1% was me being polite while you finished presenting."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY and "\r" not in ENTRY
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
