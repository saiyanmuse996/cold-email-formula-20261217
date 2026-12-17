"""Name trigger cost: one entry, written verbatim for the blind judge."""

import os

ENTRY = "[Name] + [trigger] + [cost of waiting]? e.g. 'Maya — new warehouse, still paying overtime to find boxes?' Specific enough that it cannot be spam."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
