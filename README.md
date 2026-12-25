[![Validate Menu Data](https://github.com/martianbose/globebite-brand-os/actions/workflows/validate-data.yml/badge.svg)](https://github.com/martianbose/globebite-brand-os/actions/workflows/validate-data.yml)

# GlobeBite Brand OS

Open-source blueprint for a modular global fast-food brand: schema-validated menus, cross-checked recipe SKUs, waste-aware unit economics, multi-station kitchen throughput simulation, and pytest CI.

## System Architecture

```mermaid
flowchart TB
  PR["PRs / Contributors"] --> Menu["data/menu.json"]
  PR --> Recipes["data/recipes.csv"]
  PR --> Suppliers["data/suppliers.sample.json"]
  Menu --> Integrity["tests/test_menu_integrity.py"]
  Recipes --> Integrity
  Menu --> Econ["calculators/unit_economics.py"]
  Suppliers --> OpsTests["tests/test_ops_and_sim.py"]
  Sim["calculators/throughput_sim.py"] --> OpsTests
  Integrity --> CI[".github/workflows/validate-data.yml"]
  OpsTests --> CI
  Econ --> CI
```

## Restaurant Layout

See [docs/layout.md](docs/layout.md) for the FOH/BOH floor plan and station flow.

## Local Verification

```zsh
PYTHONPATH=. pytest -v
PYTHONPATH=. python3 calculators/unit_economics.py
PYTHONPATH=. python3 calculators/throughput_sim.py
```

## License

MIT - see [LICENSE](LICENSE).
