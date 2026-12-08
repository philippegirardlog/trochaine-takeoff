# trochaine-takeoff

Finds wall/assembly references (F2, F3, C1…) on architectural plan PDFs, highlights each one with its own colour, measures its length at scale and computes the wall surface. Output: a masked PDF plus page-by-page and per-reference tables.

## Setup

```bash
git clone https://github.com/philippegirardlog/trochaine-takeoff.git
cd trochaine-takeoff
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -e ".[dev]"
pytest
```

## Run a project

1. Copy the client PDF into `projects/<project>/input/` (git-ignored).
2. List the tags: `python -m takeoff tags projects/26-088-paul-gerin-lajoie`
3. Record findings and judgment calls in `project.yaml`.
4. Produce outputs: `python -m takeoff run projects/26-088-paul-gerin-lajoie`
   → `output/*_masques.pdf`, `output/releve_par_page.csv`, `output/totaux_par_reference.csv`

## Project 26-088 results

| Ref | Colour | Surface |
|---|---|---|
| F3 | Teal | 151.9 m² (1 635 pi²) |
| F2 | Green | 56.6 m² (610 pi²) |
| C1 | Orange | 17.8 m² (192 pi²) |
| C1a | Purple | 12.4 m² (133 pi²) |
| C2 | Pink | 7.5 m² (80 pi²) |

See `CLAUDE.md` for the method and the rules applied.
