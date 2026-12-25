from __future__ import annotations
import json, statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def simulate_stations(prep_times_sec: list[int], stations: int = 2) -> dict[str, float | int]:
    if stations < 1: raise ValueError('stations must be >= 1')
    loads = [0] * stations
    completions = []
    for t in prep_times_sec:
        if t < 0: raise ValueError('prep time must be >= 0')
        i = loads.index(min(loads))
        loads[i] += t
        completions.append(loads[i])
    return {'orders': len(prep_times_sec), 'stations': stations, 'makespan_sec': max(loads) if loads else 0, 'avg_completion_sec': round(statistics.mean(completions), 1) if completions else 0.0}

def simulate_menu_batch(menu_path: Path = ROOT / 'data/menu.json', stations: int = 2) -> dict[str, float | int]:
    items = json.loads(menu_path.read_text(encoding='utf-8'))
    return simulate_stations([int(i['target_prep_sec']) for i in items], stations=stations)

if __name__ == '__main__': print(simulate_menu_batch(stations=2))
