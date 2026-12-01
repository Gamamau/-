#!/usr/bin/env python3
"""Import vehicle renders into the PNG preview directory used by ENT."""
from __future__ import annotations
import argparse, re, shutil, sys
from pathlib import Path
MODEL_NAME = re.compile(r"^[a-z0-9_]+$", re.IGNORECASE)
def main() -> int:
    parser = argparse.ArgumentParser(description="Copy rendered GTA vehicle PNGs into ENT's vehicle_previews folder.")
    parser.add_argument("source", type=Path, help="Folder containing rendered PNG files")
    parser.add_argument("--dest", type=Path, default=Path("vehicle_previews"), help="Destination folder (default: ./vehicle_previews)")
    parser.add_argument("--replace", action="store_true", help="Replace existing preview files with the same model name")
    args = parser.parse_args()
    source, dest = args.source.expanduser().resolve(), args.dest.expanduser().resolve()
    if not source.is_dir(): parser.error(f"Source folder does not exist: {source}")
    files = sorted(source.rglob("*.png"))
    if not files: parser.error(f"No PNG files found under: {source}")
    dest.mkdir(parents=True, exist_ok=True)
    copied = skipped = 0
    for image in files:
        model = image.stem.lower()
        if not MODEL_NAME.fullmatch(model):
            print(f"SKIP invalid model filename: {image.name}"); skipped += 1; continue
        target = dest / f"{model}.png"
        if target.exists() and not args.replace:
            print(f"KEEP existing: {target.name}"); skipped += 1; continue
        if image.resolve() == target.resolve():
            print(f"KEEP already in destination: {target.name}"); skipped += 1; continue
        shutil.copy2(image, target); print(f"IMPORTED {model}"); copied += 1
    print(f"\\nImported: {copied}; skipped: {skipped}; destination: {dest}")
    return 0 if copied else 2
if __name__ == "__main__": sys.exit(main())
