# GlobeBite Brand OS

Open-source blueprint for a modular global fast-food brand: schema-validated menus, cross-checked recipe SKUs, waste-aware unit economics, and pytest CI.

## Catalog & Economics (6% Waste, 2.9% Fee)

| ID | Item | Price | COGS | Margin |
|---|---|---:|---:|---:|
| `gb-kol-01` | Calcutta Chili-Lime Crunch Roll | $8.49 | $2.65 | $5.60 |
| `gb-tyo-02` | Shibuya Soy-Garlic Crunch Bowl | $10.29 | $2.68 | $7.31 |
| `gb-cdmx-03` | CDMX Chipotle-Lime Crunch Wrap | $8.99 | $2.45 | $6.28 |
| `gb-bey-04` | Levant Za'atar Toum Pocket | $8.79 | $2.27 | $6.26 |
| `gb-lis-05` | Atlantic Peri-Furikake Fries | $4.49 | $0.78 | $3.58 |
| `gb-lon-06` | London Crispy Roll & Fries Combo | $11.99 | $2.94 | $8.70 |

## Local Verification

```zsh
PYTHONPATH=. pytest -v
PYTHONPATH=. python3 calculators/unit_economics.py
```

## License

MIT — see [LICENSE](LICENSE).
