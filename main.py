#!/usr/bin/env python3
"""Last Slice, One Line — make.fun bounty entry.

Writes a single one-liner, in the voice of the last slice of pizza
nobody took, to /output/entry.txt.
"""

import os

LINE = "The fridge light clicked on, the lid lifted, and seven hands passed over me like I was the terms and conditions."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
