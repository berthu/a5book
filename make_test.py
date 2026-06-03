#!/usr/bin/env python3
"""Generate a simple numbered test PDF for verifying imposition."""

import sys
from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def make_test(output_path: Path, pages: int = 8) -> None:
    c = canvas.Canvas(str(output_path), pagesize=letter)
    w, h = letter
    for i in range(1, pages + 1):
        c.drawString(w / 2 - 10, h / 2, str(i))
        c.showPage()
    c.save()
    print(f"Created {output_path} with {pages} pages")


if __name__ == "__main__":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    make_test(Path(sys.argv[1]), n)
