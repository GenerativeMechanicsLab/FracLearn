from __future__ import annotations

import hashlib
import json
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "manifests" / "release_files.json").read_text())
errors = []
for record in manifest["files"]:
    path = root / record["destination"]
    if not path.is_file():
        errors.append(f"missing: {record['destination']}")
    elif sha256(path) != record["exported_sha256"]:
        errors.append(f"checksum: {record['destination']}")
if errors:
    raise SystemExit("record verification failed:\n" + "\n".join(errors))
print(f"record_verification=pass files={len(manifest['files'])}")
