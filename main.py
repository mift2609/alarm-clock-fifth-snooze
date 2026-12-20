#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text.

The clock narrates its own defeat: after five snoozes it stops
arguing and simply records that the blanket won.
"""
import os
from pathlib import Path

LINE = "Snooze five. Witnesses agree: gym shoes surrendered, cold floor gave up, 9am meeting accepted the blanket won custody of you. I tried."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)

if __name__ == "__main__":
    main()
