from pathlib import Path

entry = "'I'll answer Lena properly tonight,' I promise at 7:04, reflagging her Sunday-lunch text for the fourth morning so tonight-me inherits it, plus interest."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
