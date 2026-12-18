"""Entry for the make.fun bounty "The Funniest Excuse for Missing a Meeting".

Writes one English sentence (at most 20 words) to /output/entry.txt.
"""

import os

LINE = (
    "Sorry boss, I held the door for everyone entering my own meeting "
    "and wished them luck."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local test run where /output is not writable: fall back to a
        # local output folder next to this script.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        out_path = os.path.join(local_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
