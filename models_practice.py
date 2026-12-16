class Order:
    MAX_QUANTITY = 10  # business rule

    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price

    def total(self):
        return self.quantity * self.price

    def can_order(self):
        return 1 <= self.quantity <= self.MAX_QUANTITY

    def __str__(self):
        return f"{self.customer}: {self.quantity} x {self.item}, total {self.total():.2f}"

    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
            "total": self.total(),
        }


if __name__ == "__main__":
    orders = [
        Order("Ana", "Milk Tea", 2, 95),
        Order("Ben", "Burger", 5, 120),
        Order("Carla", "Pizza", 12, 250),
    ]

    print("--- All orders ---")
    for order in orders:
        print(f"Object: {order}")
        print(f"Dictionary: {order.to_dict()}")

    print("--- Rule test (maximum 10) ---")
    for order in (orders[0], orders[2]):  # one valid, one invalid
        result = "ACCEPTED" if order.can_order() else "REFUSED"
        print(f"{order.customer}, quantity {order.quantity}: {result}")