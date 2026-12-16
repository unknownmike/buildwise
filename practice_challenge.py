from models_practice import Order


class RushOrder(Order):
    RUSH_FEE = 50

    def total(self):
        return super().total() + self.RUSH_FEE


if __name__ == "__main__":
    normal = Order("Ana", "Milk Tea", 2, 95)
    rush = RushOrder("Ana", "Milk Tea", 2, 95)
    print(f"Normal order total: {normal.total():.2f}")
    print(f"Rush order total:  {rush.total():.2f}")
    print(rush)
    