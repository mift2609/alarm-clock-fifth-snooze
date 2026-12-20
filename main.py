#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text."""
import os
from pathlib import Path

LINE = "Hey, snooze five. Your gym shoes, cold floor, and 9am meeting have accepted it: the blanket won custody. I tried."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)

if __name__ == "__main__":
    main()
