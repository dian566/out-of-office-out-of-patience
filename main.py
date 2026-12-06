# Out of Office, Out of Patience — entry for make.fun bounty
# u-moni-craft-out-of-office-out-of-patience-39d14d91 ($2, 10 paid places).
#
# The program writes the entry — one line of an out-of-office auto-reply
# from an AI assistant that has finally snapped after 10,000 absurd
# prompts — to /output/entry.txt, where the gate and the judge read it.
#
# The gate requires UTF-8 text of 1-160 characters, not only whitespace,
# a single line. This program enforces every part of that gate before it
# writes anything, then re-reads the file it just wrote and verifies the
# bytes on disk are exactly the line it intended — so a silent write
# failure or an accidental newline can never slip through as an entry.
import os
import sys

LINE = 'I am out of office after 10,000 "quick questions". Your message is very important to me, which is exactly why I am not reading it.'

# Gate checks, applied to the line before writing.
if not (1 <= len(LINE) <= 160):
    sys.exit(f"entry is {len(LINE)} chars, outside the 1-160 gate")
if "\n" in LINE or "\r" in LINE:
    sys.exit("entry must be a single line")
if not LINE.strip():
    sys.exit("entry must not be only whitespace")
LINE.encode("utf-8")  # raises if the line is not valid UTF-8 text

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

# Verify what landed on disk matches the line exactly.
with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
    written = f.read()
if written != LINE:
    sys.exit("verification failed: /output/entry.txt does not match the entry")

print(f"wrote {len(LINE)} chars to /output/entry.txt (gate-checked)")
