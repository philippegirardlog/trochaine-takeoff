"""Turn the project's findings (project.yaml) into measured rows."""
from dataclasses import dataclass, field

from .geometry import polyline_length
from .scale import metres_per_point

SQFT_PER_M2 = 10.7639


@dataclass
class Row:
    page: int
    sheet: str
    ref: str
    found_by: str
    length_m: float | None
    height_m: float | None
    length_basis: str = ""
    height_basis: str = ""
    client_ft2: float | None = None
    polyline: list = field(default_factory=list)

    @property
    def area_m2(self) -> float | None:
        if self.length_m is None or self.height_m is None:
            return None
        return self.length_m * self.height_m

    @property
    def area_ft2(self) -> float | None:
        a = self.area_m2
        return None if a is None else a * SQFT_PER_M2


def build_rows(project: dict) -> list[Row]:
    default_scale = project.get("default_scale", 50)
    rows = []
    for f in project["findings"]:
        poly = [tuple(p) for p in f.get("polyline", [])]
        length = f.get("length_m")
        if length is None and poly and f.get("measured", True):
            length = polyline_length(poly) * metres_per_point(f.get("scale", default_scale))
        rows.append(Row(
            page=f["page"], sheet=f["sheet"], ref=f["ref"], found_by=f["found_by"],
            length_m=None if length is None else round(length, 2),
            height_m=f.get("height_m"),
            length_basis=f.get("length_basis", ""), height_basis=f.get("height_basis", ""),
            client_ft2=f.get("client_ft2"), polyline=poly,
        ))
    return rows


def totals_by_ref(rows: list[Row]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for r in rows:
        if r.area_m2 is None:
            continue
        t = out.setdefault(r.ref, {"length_m": 0.0, "area_m2": 0.0, "pages": []})
        t["length_m"] += r.length_m
        t["area_m2"] += r.area_m2
        if r.page not in t["pages"]:
            t["pages"].append(r.page)
    for t in out.values():
        t["area_ft2"] = t["area_m2"] * SQFT_PER_M2
    return out
