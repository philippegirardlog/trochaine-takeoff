"""Command line: python -m takeoff <command> <project_dir>

  tags  <project_dir>   list reference tags found in the plans (square = wall ref, round = note)
  run   <project_dir>   measure findings, write masked PDF + CSV tables to output/
"""
import argparse
import pathlib

import yaml

from .mask import draw_masks
from .measure import build_rows
from .report import write_reports
from .tags import find_tags

ROOT = pathlib.Path(__file__).resolve().parents[2]


def load(project_dir: pathlib.Path):
    project = yaml.safe_load((project_dir / "project.yaml").read_text(encoding="utf-8"))
    colors = yaml.safe_load((ROOT / "config" / "colors.yaml").read_text(encoding="utf-8"))
    return project, colors


def cmd_tags(project_dir: pathlib.Path):
    project, _ = load(project_dir)
    pdf = project_dir / "input" / project["plans_pdf"]
    for t in find_tags(str(pdf), set(project["references"])):
        print(f"page {t.page:>3}  {t.ref:<4} {t.shape:<7} ({t.x}, {t.y})")


def cmd_run(project_dir: pathlib.Path):
    project, colors = load(project_dir)
    pdf = project_dir / "input" / project["plans_pdf"]
    out = project_dir / "output"
    out.mkdir(exist_ok=True)
    rows = build_rows(project)
    draw_masks(str(pdf), str(out / project.get("output_pdf", "plans_masques.pdf")), rows,
               project.get("tags", []), colors)
    totals = write_reports(rows, colors, str(out))
    for ref, t in totals.items():
        print(f"{ref:<4} {t['length_m']:7.2f} m  {t['area_m2']:7.1f} m²  {t['area_ft2']:6.0f} pi²")


def main():
    ap = argparse.ArgumentParser(prog="takeoff")
    ap.add_argument("command", choices=["tags", "run"])
    ap.add_argument("project_dir", type=pathlib.Path)
    a = ap.parse_args()
    {"tags": cmd_tags, "run": cmd_run}[a.command](a.project_dir)


if __name__ == "__main__":
    main()
