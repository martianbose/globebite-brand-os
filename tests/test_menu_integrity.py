import json
from pathlib import Path
import jsonschema
from calculators.unit_economics import evaluate_menu, load_recipes

ROOT = Path(__file__).resolve().parents[1]
SKU_ALLERGENS = {'base-paratha-8in': {'gluten'}, 'prot-crispy-thigh': set(), 'sauce-kasundi-mint': {'mustard', 'egg'}, 'side-fries-cut': set()}

def test_schema_unique_ids_and_sku_joins():
    schema = json.loads((ROOT / 'schemas/menu-item.schema.json').read_text(encoding='utf-8'))
    menu = json.loads((ROOT / 'data/menu.json').read_text(encoding='utf-8'))
    jsonschema.validate(instance=menu, schema=schema)
    ids = [m['id'] for m in menu]
    assert len(ids) == len(set(ids))
    recipes = load_recipes(ROOT / 'data/recipes.csv')
    missing = [(m['id'], c['sku']) for m in menu for c in m['components'] if c['sku'] not in recipes]
    assert not missing

def test_combo_allergens_and_margins():
    menu = json.loads((ROOT / 'data/menu.json').read_text(encoding='utf-8'))
    for m in menu:
        if m.get('category') == 'combo':
            declared = set(m.get('allergens', []))
            expected = set().union(*(SKU_ALLERGENS.get(c['sku'], set()) for c in m['components']))
            assert expected.issubset(declared)
    rows = evaluate_menu(waste_rate=0.06)
    assert len(rows) == 6 and all(r['cogs'] > 0 and r['margin'] > 0 for r in rows)
