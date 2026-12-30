"""Check the archive or restore the split ZIP. Python 3.9+."""
import argparse
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--restore", action="store_true", help="join split archives in restored/")
args = parser.parse_args()
records = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
for name, record in records.items():
    digest = hashlib.sha256()
    parts = record["parts"]
    for part in parts:
        digest.update((root / part).read_bytes())
    if digest.hexdigest() != record["sha256"]:
        raise SystemExit(f"Checksum mismatch: {name}")
    if args.restore and len(parts) > 1:
        target = root / "restored" / name
        target.parent.mkdir(exist_ok=True)
        with target.open("xb") as output:
            for part in parts:
                output.write((root / part).read_bytes())
        print(target)
print(f"PASS: {len(records)} files")
