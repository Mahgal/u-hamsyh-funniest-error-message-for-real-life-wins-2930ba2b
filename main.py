"""Funniest Error Message for Real Life Wins. Writes the entry line to /output/entry.txt."""
import os
LINE = "ERROR 404: Motivation not found. The file 'Monday' exists, but your permission to care about it has expired; please retry after coffee."
def main() -> None:
    line = LINE.strip()  # single gated line
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
