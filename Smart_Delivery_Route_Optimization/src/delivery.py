
class Delivery:

    def __init__(self, delivery_id, customer, location, priority):
        self.delivery_id = delivery_id
        self.customer = customer
        self.location = location
        self.priority = priority

    def display(self):
        print(
            f"ID: {self.delivery_id} | "
            f"Customer: {self.customer} | "
            f"Location: {self.location} | "
            f"Priority: {self.priority}"
        )


class DeliveryManager:

    def __init__(self):
        self.deliveries = []

    def add_delivery(self, delivery):
        self.deliveries.append(delivery)

    def display_deliveries(self):
        if not self.deliveries:
            print("No deliveries available.")
            return

        print("\n--- DELIVERY ORDERS ---")

        for delivery in self.deliveries:
            delivery.display()


if __name__ == "__main__":

    manager = DeliveryManager()

    manager.add_delivery(Delivery(1, "Rahul", "A", 2))
    manager.add_delivery(Delivery(2, "Aman", "C", 1))
    manager.add_delivery(Delivery(3, "Priya", "E", 3))
    manager.add_delivery(Delivery(4, "Rohit", "D", 2))

    manager.display_deliveries()
