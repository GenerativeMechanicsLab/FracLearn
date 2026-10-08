from __future__ import annotations

import os
from pathlib import Path


def load_env_file(path: Path) -> bool:
    """Load KEY=VALUE lines into os.environ without adding a dotenv dependency.

    Existing environment variables win over file values. Returns True if the
    file exists and was read.
    """
    if not path.exists():
        return False
    with path.open("r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value
    return True

