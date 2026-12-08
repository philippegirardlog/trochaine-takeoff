"""Draw colour masks, tag circles and a legend box on the plan PDF."""
import pymupdf

from .measure import Row


def hex_to_rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def draw_masks(src: str, dst: str, rows: list[Row], tags: list[dict], colors: dict,
               opacity: float = 0.45, width: float = 9, legend_at=(40, 1440)):
    doc = pymupdf.open(src)
    pages = sorted({r.page for r in rows} | {t["page"] for t in tags})
    for pno in pages:
        page = doc[pno - 1]
        page_rows = [r for r in rows if r.page == pno]
        for r in page_rows:
            if len(r.polyline) < 2:
                continue
            sh = page.new_shape()
            sh.draw_polyline([pymupdf.Point(*p) for p in r.polyline])
            sh.finish(color=hex_to_rgb(colors[r.ref]["hex"]), width=width, stroke_opacity=opacity,
                      closePath=False, lineCap=1, lineJoin=1)
            sh.commit()
        for t in (t for t in tags if t["page"] == pno):
            page.draw_circle(pymupdf.Point(t["x"], t["y"]), 16,
                             color=hex_to_rgb(colors[t["ref"]]["hex"]), width=3)
        _legend(page, pno, page_rows, colors, legend_at)
    doc.save(dst, garbage=3, deflate=True)


def _legend(page, pno, rows, colors, at):
    x0, y0 = at
    lines = [f"MASQUE DES RÉFÉRENCES – page {pno}"]
    measured = [r for r in rows if r.area_m2 is not None]
    for r in measured:
        kind = "tag" if r.found_by.lower().startswith("tag") else "inféré"
        lines.append((r.ref, f"{r.ref}: {r.length_m:.2f} m x {r.height_m:.2f} m = "
                             f"{r.area_m2:.1f} m² ({r.area_ft2:.0f} pi²)  [{kind}]"))
    if not measured:
        lines.append((None, "Repère(s) en coupe/détail seulement – non mesuré (évite le double compte)"))
    h = 22 + 18 * len(lines)
    page.draw_rect(pymupdf.Rect(x0, y0, x0 + 620, y0 + h), color=(0, 0, 0), fill=(1, 1, 1), width=1)
    page.insert_text((x0 + 8, y0 + 16), lines[0], fontsize=11, fontname="hebo")
    for i, (ref, txt) in enumerate(lines[1:]):
        yy = y0 + 34 + 18 * i
        if ref:
            c = hex_to_rgb(colors[ref]["hex"])
            page.draw_rect(pymupdf.Rect(x0 + 8, yy - 10, x0 + 24, yy + 2), color=c, fill=c, fill_opacity=0.6)
        page.insert_text((x0 + 30, yy), txt, fontsize=9, fontname="helv")
