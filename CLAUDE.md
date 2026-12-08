# Method for plan takeoffs

## Goal
For each reference defined on the plans' legend sheet, find every occurrence, mask it in its colour (`config/colors.yaml`), measure length × height = wall surface, and report page by page.

## Rules
- **Square box = wall reference; circle/octagon = construction note.** Codes overlap (C1 can be both). Use `takeoff tags` and the `shape` column; never count round ones.
- **Measure plan views only.** A tag that appears only in a section or detail view is logged but not measured, so the same wall isn't counted twice.
- **Dimensions beat scaling.** If a written dimension covers the wall, use it (`length_m`). Otherwise scale the polyline (1:50 default; verify scale against at least one dimension per sheet).
- **Untagged foundation walls:** the navy dash-dot line (RGB 0,0,0.53) is the new waterproofing membrane; notes "C6 – réfection des murs de fondation" point at it. Treat it as F3 unless tagged otherwise, and mark `found_by: Inferred`. Extract it with `geometry.colored_segments`.
- **Heights:** use a section view's membrane height when one exists; otherwise the room HSP from the finish table (interior walls) or 8 ft (2.44 m, the client convention) for foundation walls. Always record the basis.
- **One wall, two tags:** count it once and note it in `found_by`.
- **Red dashed line (fire separation 1 h)** runs along existing walls too; only the new partition the C2 tag points at is C2.

## Checks before delivering
- `pytest` passes.
- Compare against the client's survey where one exists (`client_ft2`); explain gaps over ~5%.
- Open the masked PDF and confirm each mask sits on the right wall.

## Data handling
Client PDFs stay out of git (`.gitignore`). Commit only `project.yaml` and code.
