"""Write the one-line entry to /output/entry.txt.

Standard library only. Set MAKEFUN_OUTPUT_DIR to redirect the output
directory for local testing; the grader uses /output.
"""
import os
from pathlib import Path

LINE = 'Fry the egg in chili crisp until the edges lace, slide it over hot rice with the oil, scallions and lemon: one pan, crackly, saucy, awake.'
CAP = 199


def main() -> None:
    if not 1 <= len(LINE) <= CAP:
        raise ValueError(f"entry must be 1..{CAP} characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
