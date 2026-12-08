"""Vector geometry extraction from plan pages."""
import math

import pymupdf

Point = tuple[float, float]


def polyline_length(points: list[Point]) -> float:
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:]))


def colored_segments(pdf_path: str, page: int, rgb: tuple[float, float, float],
                     clip: tuple[float, float, float, float] | None = None, tol: float = 0.02):
    """All straight segments drawn in a given stroke colour (e.g. the navy waterproofing line)."""
    doc = pymupdf.open(pdf_path)
    p = doc[page - 1]
    box = pymupdf.Rect(*clip) if clip else None
    segs = []
    for d in p.get_drawings():
        c = d.get("color")
        if not c or any(abs(a - b) > tol for a, b in zip(c, rgb)):
            continue
        for it in d["items"]:
            if it[0] != "l":
                continue
            a, b = it[1], it[2]
            if box and not (box.contains(a) and box.contains(b)):
                continue
            segs.append((a.x, a.y, b.x, b.y))
    return segs


def merge_dashes(segs, gap: float = 12.0):
    """Merge dashed collinear horizontal/vertical pieces into runs.

    Returns (runs, others): runs are (orientation, coord, start, end); others are slanted segments.
    """
    horiz, vert, others = {}, {}, []
    for x0, y0, x1, y1 in segs:
        if abs(y0 - y1) < 0.3:
            horiz.setdefault(round(y0), []).append((min(x0, x1), max(x0, x1)))
        elif abs(x0 - x1) < 0.3:
            vert.setdefault(round(x0), []).append((min(y0, y1), max(y0, y1)))
        else:
            others.append((x0, y0, x1, y1))

    def runs(groups, orient):
        out = []
        for k, iv in groups.items():
            iv.sort()
            a, b = iv[0]
            for s, e in iv[1:]:
                if s - b <= gap:
                    b = max(b, e)
                else:
                    out.append((orient, k, a, b))
                    a, b = s, e
            out.append((orient, k, a, b))
        return out

    return runs(horiz, "H") + runs(vert, "V"), others


def extent_length(segs) -> float:
    """Length between the two extreme endpoints (for one straight, possibly sloped, dashed line)."""
    pts = [(s[0], s[1]) for s in segs] + [(s[2], s[3]) for s in segs]
    a = min(pts)
    b = max(pts)
    return math.hypot(b[0] - a[0], b[1] - a[1])
