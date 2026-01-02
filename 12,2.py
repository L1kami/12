class Product:
    def __init__(self, price: float, description: str, dimensions: str):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.price = price
        self.description = description
        self.dimensions = dimensions

    def __str__(self):
        return f"{self.description} (Dims: {self.dimensions}) - ${self.price:.2f}"


class Customer:
    def __init__(self, surname: str, name: str, patronymic: str, phone: str):
        self.surname = surname
        self.name = name
        self.patronymic = patronymic
        self.phone = phone

    def __str__(self):
        return f"{self.surname} {self.name} {self.patronymic}, Phone: {self.phone}"


class Order:
    def __init__(self, customer: Customer):
        self.customer = customer
        self.products: dict[Product, int] = {}

    def add_product(self, product: Product, quantity: int):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if product in self.products:
            self.products[product] += quantity
        else:
            self.products[product] = quantity

    def calculate_total(self) -> float:
        return sum(product.price * quantity for product, quantity in self.products.items())

    def __str__(self):
        header = f"Order for: {self.customer}\n--- Items ---"
        items_str = ""
        for index, (product, quantity) in enumerate(self.products.items(), 1):
            subtotal = product.price * quantity
            items_str += f"\n{index}. {product.description} x {quantity} = ${subtotal:.2f}"

        total = f"\n-------------\nTotal Value: ${self.calculate_total():.2f}"
        return header + items_str + total


if __name__ == "__main__":
    try:
        p1 = Product(999.99, "Smartphone X", "150x70x8mm")
        p2 = Product(49.50, "Wireless Charger", "100x100x15mm")
        p3 = Product(1200.00, "Laptop Pro", "350x240x18mm")

        customer = Customer("Shevchenko", "Andriy", "Mykolayovych", "+380501234567")

        order = Order(customer)
        order.add_product(p1, 1)
        order.add_product(p2, 2)
        order.add_product(p3, 1)

        print(order)

    except ValueError as e:
        print(f"Error: {e}")