import json
from pathlib import Path
from calculators.throughput_sim import simulate_menu_batch, simulate_stations

ROOT = Path(__file__).resolve().parents[1]

def test_ops_and_localization():
    assert simulate_stations([75, 65, 90, 70], 2)['makespan_sec'] < simulate_stations([75, 65, 90, 70], 1)['makespan_sec']
    assert simulate_menu_batch(stations=2)['orders'] == 6
    suppliers = json.loads((ROOT / 'data/suppliers.sample.json').read_text(encoding='utf-8'))
    menu = json.loads((ROOT / 'data/menu.json').read_text(encoding='utf-8'))
    covered = {r for s in suppliers for r in s['regions_covered']}
    assert {m['region'] for m in menu}.issubset(covered)
    loc = (ROOT / 'docs/localization.md').read_text(encoding='utf-8').lower()
    assert 'halal' in loc and 'vegan' in loc
