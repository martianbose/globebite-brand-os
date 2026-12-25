from __future__ import annotations
import csv, json
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

@dataclass
class MenuEconomics:
    price: float
    ingredient_cost: float
    packaging_cost: float
    waste_rate: float = 0.06
    payment_fee_rate: float = 0.029

    @property
    def cogs(self) -> float:
        return self.ingredient_cost * (1.0 + self.waste_rate) + self.packaging_cost

    @property
    def gross_margin(self) -> float:
        return self.price - self.cogs - (self.price * self.payment_fee_rate)

def load_recipes(csv_path: Path = ROOT / "data/recipes.csv") -> dict[str, float]:
    with csv_path.open(newline="", encoding="utf-8") as f:
        return {r["sku"].strip(): float(r["cost_usd"]) for r in csv.DictReader(f)}

def evaluate_menu(waste_rate: float = 0.06) -> list[dict]:
    rec = load_recipes()
    menu = json.loads((ROOT / "data/menu.json").read_text(encoding="utf-8"))
    out = []
    for m in menu:
        ing = sum(rec[c["sku"]] * float(c["qty"]) for c in m["components"])
        econ = MenuEconomics(float(m["price_usd"]), ing, float(m["packaging_cost_usd"]), waste_rate)
        out.append({"id": m["id"], "price": econ.price, "cogs": round(econ.cogs, 2), "margin": round(econ.gross_margin, 2)})
    return out

if __name__ == "__main__":
    for row in evaluate_menu():
        print(row)
