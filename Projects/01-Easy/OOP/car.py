### OOP Car ###

# You can add the `class Car` in another file, and import it with `from car import Car`

class Car:
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You drive the {self.color} {self.model}")

    def stop(self):
        print(f"You stop the {self.color} {self.model}")

    def describe(self):
        print(f"{self.year} {self.color} {self.model}")

# ===============================================================

car1 = Car("Mustang", 2022, "Red", False)
car2 = Car("Corvette", 2015, "Yellow", False)
car3 = Car("Charger", 1996, "Blue", False)

print(car1.model)
print(car1.year)
print(car1.color)
print(car1.for_sale)

car1.drive()
car2.stop()
car3.describe()

