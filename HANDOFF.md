# Handoff – where this work stands (2026-12-08)

Started in a Claude chat session; continue here in Claude Code.

## Done
- Project 26-088 (École Paul-Gérin-Lajoie-D'Outremont) fully processed: 5 references (F2, F3, C1, C1a, C2) found, masked and measured. Totals: F3 151.9 m², F2 56.6 m², C1 17.8 m², C1a 12.4 m², C2 7.5 m² (246.2 m² in all).
- Benchmarked against the client's ConstructBuy survey (ref 26-406): lengths within ~2%; differences come from wall heights (see `project.yaml`).
- Method and rules written in `CLAUDE.md`; regression tests in `tests/`.
- Shared outputs: masked PDF in Phil's Downloads (`26-088_PLANS_Archi_masques.pdf`); table in the Claude Sheet "Relevé des références – École Paul-Gérin-Lajoie (26-088)".

## Decisions taken (and why)
- Untagged foundation walls on pages 6, 12, 13 counted as F3 (same call as the client survey).
- Heights: section view where one exists (A511 3.80 m, A520 2.33 m), else 8 ft for foundations, room HSP for partitions. Confirm with the estimator.
- Page 14: C1 and C1a tags point at the same wall → counted once as C1a.
- Page 6: only the shaft enclosure is C2; the rest of the red 1 h line runs on existing walls.
- C2 tags on pages 9 and 15 are in sections/details only → not measured.

## Next steps
1. ~~Push this folder to GitHub~~ — now its own repo, `philippegirardlog/trochaine-takeoff` (one repo per customer engagement; `pgmcs.ai` holds company-wide material).
2. Confirm heights with the estimator / structural drawings and update `project.yaml`.
3. Attach the material list to each reference (A051 compositions + specs in 26-088_DEVIS_Archi.pdf) to turn surfaces into quantities.
4. Automate more of the finding step (today `project.yaml` polylines were traced by hand from tag/membrane positions).
