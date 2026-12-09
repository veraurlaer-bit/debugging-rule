"""The One-Sentence Debugging Rule -- make.fun entry.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt.
"""

import os

RULE = "If the bug only appears on the second run, the first run left something behind: clear the cache, the temp files, and your belief that runs start clean."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
