### Inheritance ###

class Food:
      def __init__(self, name, price):
            self.name = name
            self.price = price
            print(f"{self.name} Is Created From Base Class")

      def eat(self):
            return "Eat Method From Base Class"

class Orange(Food):
      def __init__(self, name, price, rate):
            super().__init__(name, price)
            self.rate = rate
            print(f"{self.name} Is Created From Derived Class, Price: {self.price}, Rate: {self.rate}")


food_one = Food("Pizza", 200)
food_two = Orange("Berger", 150, 4) # super().__init__() runs first


print(food_one.eat())
print(food_two.eat())

### Multiple Inheritance ###

class BaseOne:
    def __init__(self):
        print("Base One")

    def func_one(self):
        print("One")

class BaseTwo:
    def __init__(self):
        print("Base Two")

    def func_two(self):
        print("Two")

class Derived(BaseOne, BaseTwo):
    pass

my_var = Derived()  # it startes with BaseOne

# print(Derived.mro())  # Method Resolution Order

my_var.func_one()
my_var.func_two()

