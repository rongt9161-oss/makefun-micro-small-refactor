import os

# Entry for make.fun: Small Refactor, 214 Files, One Line.
# Writes exactly one line — the entry — to /output/entry.txt.
# One rename, 214 files: the Friday that fought back.
LINE = "Renamed one variable; 214 files, 47 tests and my entire Friday disagreed about what it used to be called."
# 105 characters — inside the 140-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
