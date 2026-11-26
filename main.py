"""The Printer Apology.

Writes one short apology line to /output/entry.txt: an apology note
from an office printer to the people who keep jamming it, feeding it
cheap paper and swearing at it.
"""

import os

# One line, at most 120 characters: the gate rejects anything longer.
LINE = "I'm sorry I ate your report. Blame the cheap paper, the staple, and page 47 of your 200-page 'urgent' novel — I choked."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
