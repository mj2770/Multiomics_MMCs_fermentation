"""Check exported files, raster resolution, and SVG parseability; not scientific QA."""
import argparse
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stem", type=Path)
    parser.add_argument("--dpi", type=float, default=600)
    args = parser.parse_args()
    png, pdf, svg = [Path(f"{args.stem}.{ext}") for ext in ("png","pdf","svg")]
    for p in (png,pdf,svg):
        if not p.is_file() or p.stat().st_size == 0:
            raise SystemExit(f"Missing or empty file: {p}")
    with Image.open(png) as im:
        im.load()
        dpi = im.info.get("dpi", (0,0))
        if min(dpi) < args.dpi-1:
            raise SystemExit(f"PNG DPI below required {args.dpi}: {dpi}")
        print(f"PNG: {im.size}, DPI {dpi}")
    if not pdf.read_bytes().startswith(b"%PDF-"):
        raise SystemExit("Invalid PDF header")
    root = ET.parse(svg).getroot()
    if not root.tag.endswith("svg"):
        raise SystemExit("Invalid SVG root")
    print("PASS: PNG, PDF header, SVG XML. Manual scientific/layout checks still required.")

if __name__ == "__main__":
    main()
