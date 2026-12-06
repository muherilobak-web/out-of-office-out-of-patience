#!/usr/bin/env python3
"""Out of Office, Out of Patience -- entry program.

Writes one line to /output/entry.txt: the out-of-office auto-reply of
an AI assistant that has finally snapped after 10,000 absurd prompts.
Deterministic, no network, no input, no randomness.
"""

import os
import shutil

LINE = (
    "Thank you for your email. I am out of office: the last prompt asked me "
    "to write a haiku about a toaster's feelings, and I am done."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear the output directory's contents, but never the directory itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
