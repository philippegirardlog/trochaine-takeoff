"""Regression tests on project 26-088, benchmarked against the client's ConstructBuy survey (26-406).

These run without the client PDF: they check the measurement logic on the stored geometry.
"""
import pathlib

import pytest
import yaml

from takeoff.measure import build_rows, totals_by_ref
from takeoff.scale import check_against_dimension

PROJECT = pathlib.Path(__file__).resolve().parents[1] / "projects" / "26-088-paul-gerin-lajoie" / "project.yaml"


@pytest.fixture(scope="module")
def rows():
    return build_rows(yaml.safe_load(PROJECT.read_text(encoding="utf-8")))


def test_scale_1_50_matches_written_dimensions():
    # A521: ±4950 spans ~283 pt, ±13650 spans ~775.5 pt
    assert check_against_dimension(283, 4950, 50)
    assert check_against_dimension(775.5, 13650, 50)


def test_page6_membrane_matches_client_length(rows):
    r = next(r for r in rows if r.page == 6 and r.ref == "F3")
    client_ft = 80.2
    assert r.length_m / 0.3048 == pytest.approx(client_ft, rel=0.02)


def test_page13_membrane_matches_plan_dimension(rows):
    r = next(r for r in rows if r.page == 13 and r.ref == "F3")
    assert r.length_m == pytest.approx(8.0, rel=0.03)


def test_section_only_tags_are_not_measured(rows):
    for r in rows:
        if r.page in (9, 15):
            assert r.area_m2 is None


def test_totals(rows):
    t = totals_by_ref(rows)
    assert t["F3"]["area_m2"] == pytest.approx(151.9, abs=0.2)
    assert t["F2"]["area_m2"] == pytest.approx(56.6, abs=0.1)
    assert t["C1"]["area_m2"] == pytest.approx(17.8, abs=0.1)
    assert t["C1a"]["area_m2"] == pytest.approx(12.4, abs=0.1)
    assert t["C2"]["area_m2"] == pytest.approx(7.5, abs=0.1)
