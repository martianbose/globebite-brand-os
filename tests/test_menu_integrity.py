import json
from pathlib import Path
import jsonschema
from calculators.unit_economics import evaluate_menu, load_recipes

ROOT = Path(__file__).resolve().parents[1]

def test_schema_and_sku_joins():
    schema = json.loads((ROOT / "schemas/menu-item.schema.json").read_text(encoding="utf-8"))
    menu = json.loads((ROOT / "data/menu.json").read_text(encoding="utf-8"))
    jsonschema.validate(instance=menu, schema=schema)

    recipes = load_recipes(ROOT / "data/recipes.csv")
    missing = [
        (item["id"], comp["sku"])
        for item in menu
        for comp in item["components"]
        if comp["sku"] not in recipes
    ]
    assert not missing, f"Missing recipe SKUs: {missing}"

def test_positive_margins():
    rows = evaluate_menu(waste_rate=0.06)
    assert len(rows) == 6
    assert all(r["cogs"] > 0 and r["margin"] > 0 for r in rows)
