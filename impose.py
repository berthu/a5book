#!/usr/bin/env python3
"""
PDF Booklet Imposition

Takes a portrait PDF and outputs a landscape PDF arranged for booklet printing.
Each output page contains two original pages side-by-side.

Ordering (for 8-page example):
  Output page 1 (front):  1 | 3
  Output page 2 (back):   4 | 2
  Output page 3 (front):  5 | 7
  Output page 4 (back):   8 | 6

Print the output double-sided with "flip on short edge", then cut each
landscape sheet vertically down the middle to produce sequential booklets.
"""

import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter, Transformation


def impose(input_path: Path, output_path: Path) -> None:
    reader = PdfReader(str(input_path))
    writer = PdfWriter()

    pages = reader.pages
    n = len(pages)

    # Pad to a multiple of 4 with blank pages
    total = ((n + 3) // 4) * 4
    blank_needed = total - n

    # Determine page size from the first page
    first = pages[0]
    w = float(first.mediabox.width)
    h = float(first.mediabox.height)

    # Output page: landscape, two input pages wide
    out_w = w * 2
    out_h = h

    def add_blank_page():
        writer.add_blank_page(width=out_w, height=out_h)

    def merge_page(src_page, tx: float, ty: float):
        """Merge src_page onto the current output page at (tx, ty)."""
        # Create a blank page if none exists yet for this output page
        pass  # handled externally

    output_page_idx = 0

    for sheet in range(total // 4):
        base = sheet * 4

        # Front side: left = base+0, right = base+2
        front_left = base + 0 if (base + 0) < n else None
        front_right = base + 2 if (base + 2) < n else None

        writer.add_blank_page(width=out_w, height=out_h)
        if front_left is not None:
            writer.pages[output_page_idx].merge_transformed_page(
                pages[front_left],
                Transformation().translate(0, 0),
            )
        if front_right is not None:
            writer.pages[output_page_idx].merge_transformed_page(
                pages[front_right],
                Transformation().translate(w, 0),
            )
        output_page_idx += 1

        # Back side: left = base+3, right = base+1
        back_left = base + 3 if (base + 3) < n else None
        back_right = base + 1 if (base + 1) < n else None

        writer.add_blank_page(width=out_w, height=out_h)
        if back_left is not None:
            writer.pages[output_page_idx].merge_transformed_page(
                pages[back_left],
                Transformation().translate(0, 0),
            )
        if back_right is not None:
            writer.pages[output_page_idx].merge_transformed_page(
                pages[back_right],
                Transformation().translate(w, 0),
            )
        output_page_idx += 1

    writer.write(str(output_path))
    print(f"Wrote {output_page_idx} pages to {output_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} input.pdf output.pdf")
        sys.exit(1)
    impose(Path(sys.argv[1]), Path(sys.argv[2]))
