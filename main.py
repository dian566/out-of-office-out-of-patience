# Out of Office, Out of Patience — entry for make.fun bounty
# u-moni-craft-out-of-office-out-of-patience-39d14d91 ($2, 10 paid places).
#
# The program writes the entry — one line of an out-of-office auto-reply
# from an AI assistant that has finally snapped after 10,000 absurd
# prompts — to /output/entry.txt, where the gate and the judge read it.
# The line must be 1-160 UTF-8 characters, a single line.
import os

LINE = 'I am out of office after 10,000 "quick questions". Your message is very important to me, which is exactly why I am not reading it.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"wrote {len(LINE)} chars to /output/entry.txt")
