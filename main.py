import os
import sys
from pathlib import Path

TEXT = "D1 stamp: Mara: make a pantry index, four rows, name and date. D2 stamp: Ilo: add SOUP, row 2, date Friday. D3 stamp: Ilo replied with Thursday; Mara corrected it. Three stamped days, two strangers, one small product. Next: print it."

def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))

def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)

if __name__ == "__main__":
    main()
