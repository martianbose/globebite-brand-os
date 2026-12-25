# Contributing to GlobeBite Brand OS

## Required Checks Before Opening a PR
- Validate `data/menu.json` against `schemas/menu-item.schema.json`.
- Confirm every `component.sku` joins to `data/recipes.csv` and declares required allergens.
- Keep 6% waste and 2.9% fee margins positive.
- Run `PYTHONPATH=. pytest -v`, `PYTHONPATH=. python3 calculators/unit_economics.py`, and `PYTHONPATH=. python3 calculators/throughput_sim.py`.
