#!/usr/bin/env python3
"""Check manifest/XML and optionally render with installed Inkscape."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--render", type=Path)
args = parser.parse_args()
assets = json.loads((root / "manifest.json").read_text())["assets"]
assert len(assets) == len(set(assets)), "Duplicate manifest entries"
actual = {p.relative_to(root).as_posix() for p in root.rglob("*.svg")}
assert actual == set(assets), (actual - set(assets), set(assets) - actual)
for name in sorted(assets):
    path = root / name
    svg = ET.parse(path).getroot()
    assert svg.tag == "{http://www.w3.org/2000/svg}svg", name
    assert svg.get("viewBox"), name
print(f"Verified {len(assets)} manifest entries and SVG XML")
if args.render:
    out = args.render.resolve()
    if out == root or root in out.parents:
        raise SystemExit("Choose an output directory outside the source profile")
    out.mkdir(parents=True, exist_ok=True)
    version = subprocess.check_output(["inkscape", "--version"], text=True).strip()
    hashes = {}
    for name in sorted(assets):
        dest = out / Path(name).with_suffix(".png")
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["inkscape", str(root / name), "--export-type=png",
                        "--export-filename=" + str(dest)], check=True)
        hashes[name] = hashlib.sha256(dest.read_bytes()).hexdigest()
    (out / "render-manifest.json").write_text(json.dumps(
        {"renderer": version, "sha256": hashes}, indent=2) + "\n")
    print(f"Rendered {len(hashes)} assets with {version}")
