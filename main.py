import os

ENTRY = "I asked my AI if I snore; my wife answered before it could, with dates, times, and exhibits."


def main():
    # One line only, and it has to fit the 140-character cap.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    out_path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
