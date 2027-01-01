#!/usr/bin/env -S uv run python
"""Compare the working files against the Rev 10 engineering freeze without changing them."""

from hashlib import file_digest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MANIFEST = HERE / "freeze.sha256"


def main() -> None:
    """Check SHA-256 digests of all listed files relative to the Rev 10 directory."""
    entries = MANIFEST.read_text(encoding="utf-8").splitlines()
    changed = []
    for entry in entries:
        expected, name = entry.split("  ", 1)
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            changed.append(name)
            continue
        with path.open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != expected:
                changed.append(name)
    if not entries or changed:
        raise SystemExit("Missing or changed Rev 10 files\n" + "\n".join(changed))
    print(f"Verified {len(entries)} Rev 10 files against {MANIFEST}")


if __name__ == "__main__":
    main()
