"""Verify the complete binary asset inventory, or regenerate it after editing."""
import argparse
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "SHA256SUMS.txt"
EXTENSIONS = {".blend", ".png", ".jpg", ".jpeg", ".mp4"}
EXCLUDED = {".git", ".codex", ".session", "versions", "checks", "renders",
            "references", "cache", "tmp", "__pycache__"}


def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def inventory():
    entries = {}
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if EXCLUDED.intersection(rel.parts) or path.suffix.lower() not in EXTENSIONS:
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            raise SystemExit(f"Check linked path: {rel}")
        if path.is_file():
            entries[rel.as_posix()] = digest(path)
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="write the current hashes")
    args = parser.parse_args()
    current = inventory()
    if not current:
        raise SystemExit("No assets found")
    if args.update:
        with MANIFEST.open("w", encoding="utf-8", newline="\n") as file:
            for name in sorted(current):
                file.write(f"{current[name]}  {name}\n")
    else:
        expected = {}
        for line in MANIFEST.read_text(encoding="utf-8").splitlines():
            value, name = line.split("  ", 1)
            expected[name] = value
        errors = sorted(name for name in current.keys() | expected.keys()
                        if current.get(name) != expected.get(name))
        if errors:
            raise SystemExit("New, missing or changed: " + ", ".join(errors))
    print(f"{len(current)} assets OK")


if __name__ == "__main__":
    main()
