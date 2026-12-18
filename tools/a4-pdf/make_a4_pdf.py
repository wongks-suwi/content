#!/usr/bin/env python3
"""Combine line-art images (coloring pages) into ONE A4 PDF, one image per page, at 300 dpi,
with the edges made crisp.

Usage:
    python make_a4_pdf.py OUT.pdf IMAGE [IMAGE ...]
    python make_a4_pdf.py pages.pdf *.png --margin-mm 10
    python make_a4_pdf.py pages.pdf *.png --no-sharpen

Requires:  pip install pillow numpy reportlab

How the sharpening works: each image is scaled up (Lanczos) to twice its final size, a smooth
contrast curve pushes the gray edge pixels toward black or white, then it is scaled down to the
final size. Lines come out solid and clean, and faint gray speckle in the white areas disappears.
It cannot add detail that is missing from the source, and it cannot repair broken lines.
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

A4_MM = (210, 297)


def crisp(im, target, lo=95.0, hi=175.0):
    """im: PIL 'L' image. Returns it resized to `target` (w, h) with crisp black/white edges."""
    tw, th = target
    big = im.resize((tw * 2, th * 2), Image.LANCZOS)
    a = np.asarray(big, dtype=np.float32)
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    t = t * t * (3 - 2 * t)  # smoothstep
    big = Image.fromarray((t * 255).astype(np.uint8), "L")
    return big.resize((tw, th), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser(description="Combine images into one A4 PDF at 300 dpi.")
    ap.add_argument("out", help="output PDF path")
    ap.add_argument("images", nargs="+", help="input images, one per page, in order")
    ap.add_argument("--dpi", type=int, default=300, help="resolution to embed at (default 300)")
    ap.add_argument("--margin-mm", type=float, default=8, help="white margin on every side (default 8)")
    ap.add_argument("--no-sharpen", action="store_true", help="only scale, do not crisp the edges")
    args = ap.parse_args()

    missing = [p for p in args.images if not os.path.isfile(p)]
    if missing:
        sys.exit("File not found: " + ", ".join(missing))

    page_w, page_h = A4
    max_w = round((A4_MM[0] - 2 * args.margin_mm) / 25.4 * args.dpi)
    max_h = round((A4_MM[1] - 2 * args.margin_mm) / 25.4 * args.dpi)

    c = canvas.Canvas(args.out, pagesize=A4, pageCompression=1)
    c.setTitle("Coloring pages A4")
    for i, path in enumerate(args.images, 1):
        im = Image.open(path).convert("L")  # line art: grayscale loses nothing and is ~3x smaller
        scale = min(max_w / im.width, max_h / im.height)
        target = (round(im.width * scale), round(im.height * scale))
        im = im.resize(target, Image.LANCZOS) if args.no_sharpen else crisp(im, target)
        w, h = im.width / args.dpi * 72, im.height / args.dpi * 72
        c.drawImage(ImageReader(im), (page_w - w) / 2, (page_h - h) / 2, w, h)
        c.showPage()
        print(f"page {i}: {os.path.basename(path)} -> {target[0]}x{target[1]} px")
    c.save()
    print(f"wrote {args.out} ({len(args.images)} pages)")


if __name__ == "__main__":
    main()
