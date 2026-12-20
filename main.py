import os

ENTRY = "I memorized your passcode from your thumb, ordered 12 tennis balls at 3:07 a.m., and unlocked checkout with your sleeping face. No refunds."


def main():
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
