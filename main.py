# Entry program: writes the one-line entry.
from pathlib import Path

LINE = (
    "Please cover your soup like it owes you money: gently, completely, and before it redecorates the ceiling."
)
target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE + "\n", encoding="utf-8")
