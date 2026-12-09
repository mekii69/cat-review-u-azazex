"""Write the cat's one-line review to OUTPUT_PATH (/output/entry.txt).

Output contract: exactly one line, 162 characters, no trailing
newline and no trailing whitespace, so the judge reads a single
review line. Deterministic: no input, no network, the same LINE
on every run. OUTPUT_PATH is /output/entry.txt, the kit-required
output path for this program/v1 competition.
"""

import os

LINE = "My human works nights, earns well, loves badly, and apologises with treats; I accept the treats, reject the apology, and knock their phone off the table at 3 a.m."
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
