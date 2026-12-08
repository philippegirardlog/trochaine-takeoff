"""Locate reference tags on plan pages.

Convention on these plans (Labbé architecte):
- a SQUARE box around a code (F2, C1a...) is a wall/assembly reference -> counted
- a CIRCLE/octagon around a code (C1, C6...) is a construction/demolition note -> ignored
The two can share the same code (e.g. C1), so the shape is what tells them apart.
"""
from dataclasses import dataclass

import pymupdf


@dataclass
class Tag:
    page: int          # 1-based
    ref: str
    x: float
    y: float
    shape: str         # "square" | "round" | "none"


def _shape_of(drawing) -> str:
    kinds = "".join(item[0] for item in drawing["items"])
    if kinds in ("llll", "re"):
        return "square"
    return "round"


def find_tags(pdf_path: str, refs: set[str], max_box: float = 40.0) -> list[Tag]:
    doc = pymupdf.open(pdf_path)
    found: list[Tag] = []
    for pno, page in enumerate(doc, start=1):
        words = [w for w in page.get_text("words") if w[4] in refs]
        if not words:
            continue
        drawings = page.get_drawings()
        for w in words:
            r = pymupdf.Rect(w[:4])
            enclosing = [d for d in drawings
                         if d["rect"].contains(r) and d["rect"].width < max_box and d["rect"].height < max_box]
            shape = "none"
            if enclosing:
                box = min(enclosing, key=lambda d: d["rect"].width * d["rect"].height)
                shape = _shape_of(box)
            c = (r.tl + r.br) / 2
            found.append(Tag(pno, w[4], round(c.x, 1), round(c.y, 1), shape))
    return found
