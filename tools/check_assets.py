"""Verify the complete binary asset inventory, or regenerate it after editing."""
import argparse
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "SHA256SUMS.txt"
EXTENSIONS = {
    ".blend", ".png", ".jpg", ".jpeg", ".mp4", ".webp", ".tga", ".tif", ".tiff",
    ".exr", ".hdr", ".dds", ".bmp", ".svg", ".gif", ".mov", ".webm", ".wav",
    ".obj", ".mtl", ".fbx", ".glb", ".gltf", ".bin", ".stl", ".usd", ".usdz",
    ".abc", ".ply", ".dae", ".ttf", ".otf",
}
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


def layout_errors(current):
    """Keep one catalogue entry and a matching cover next to each main project."""
    errors = []
    seen = {}
    for name in sorted(current):
        path = Path(name)
        prior = seen.setdefault(name.casefold(), name)
        if prior != name:
            errors.append(f"Name collision: {prior} / {name}")
        if len(path.parts) < 4 or path.parts[0] != "models":
            errors.append(f"Expected models/<category>/<project>/...: {name}")
            continue
        for part in path.parts[1:3]:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", part):
                errors.append(f"Check category or project spelling: {name}")
                break
        if path.suffix.lower() != ".blend":
            continue
        if len(path.parts) != 4:
            if path.parts[3] != "resources":
                errors.append(f"Keep main projects at the project root: {name}")
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*[.]blend", path.name):
            errors.append(f"Check project file name: {name}")
        if not (ROOT / path.with_name("README.md")).is_file():
            errors.append(f"Missing README.md for {name}")
        if not any(path.with_suffix(ext).as_posix() in current
                   for ext in (".png", ".jpg", ".jpeg")):
            errors.append(f"Missing preview for {name}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="write the current hashes")
    args = parser.parse_args()
    current = inventory()
    if not current:
        raise SystemExit("No assets found")
    errors = layout_errors(current)
    if errors:
        raise SystemExit("\n".join(errors))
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
