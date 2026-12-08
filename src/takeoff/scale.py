"""Drawing scale helpers. PDF coordinates are in points (1/72 inch)."""

MM_PER_PT = 25.4 / 72


def metres_per_point(scale_denominator: float) -> float:
    """Real-world metres represented by one PDF point at 1:scale_denominator."""
    return MM_PER_PT * scale_denominator / 1000.0


def check_against_dimension(measured_pt: float, dimension_mm: float, scale_denominator: float,
                            tolerance: float = 0.02) -> bool:
    """True if a length measured on the sheet matches a written dimension within tolerance."""
    measured_mm = measured_pt * MM_PER_PT * scale_denominator
    return abs(measured_mm - dimension_mm) <= tolerance * dimension_mm
