class Ingredient:
    def __init__(self, name, quantity=0, unit=""):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    def update_quantity(self, quantity):
        self.quantity = quantity

    def update_unit(self, unit):
        self.unit = unit

    def display(self):
        if self.unit:
            return f"{self.quantity} {self.unit} {self.name}"
        return self.name
