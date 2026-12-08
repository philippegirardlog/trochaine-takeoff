"""Write the page-by-page table and the totals as CSV."""
import csv

from .measure import Row, totals_by_ref


def _fmt(v, nd=2):
    return "" if v is None else round(v, nd)


def write_reports(rows: list[Row], colors: dict, out_dir: str):
    with open(f"{out_dir}/releve_par_page.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Page", "Sheet", "Ref", "Mask colour", "Hex", "Found by", "Length (m)", "Height (m)",
                    "Surface (m2)", "Surface (pi2)", "Client survey (pi2)", "Length basis", "Height basis"])
        for r in rows:
            c = colors.get(r.ref, {})
            w.writerow([r.page, r.sheet, r.ref, c.get("name", ""), c.get("hex", ""), r.found_by,
                        _fmt(r.length_m), _fmt(r.height_m), _fmt(r.area_m2, 1), _fmt(r.area_ft2, 0),
                        _fmt(r.client_ft2), r.length_basis, r.height_basis])
    totals = totals_by_ref(rows)
    with open(f"{out_dir}/totaux_par_reference.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Ref", "Mask colour", "Hex", "Pages", "Length (m)", "Surface (m2)", "Surface (pi2)"])
        for ref, t in totals.items():
            c = colors.get(ref, {})
            w.writerow([ref, c.get("name", ""), c.get("hex", ""), ", ".join(map(str, t["pages"])),
                        round(t["length_m"], 2), round(t["area_m2"], 1), round(t["area_ft2"])])
    return totals
