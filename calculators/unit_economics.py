from dataclasses import dataclass

@dataclass
class MenuEconomics:
    price: float
    ingredient_cost: float
    packaging_cost: float
    payment_fee_rate: float = 0.029

    @property
    def cogs(self) -> float:
        return self.ingredient_cost + self.packaging_cost

    @property
    def food_cost_pct(self) -> float:
        return (self.ingredient_cost / self.price) * 100 if self.price else 0.0

    @property
    def gross_margin(self) -> float:
        fees = self.price * self.payment_fee_rate
        return self.price - self.cogs - fees

if __name__ == "__main__":
    roll = MenuEconomics(price=8.49, ingredient_cost=2.10, packaging_cost=0.42)
    print(f"COGS: ${roll.cogs:.2f} | Food Cost: {roll.food_cost_pct:.1f}% | Margin: ${roll.gross_margin:.2f}")
