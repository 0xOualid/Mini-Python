### Getters & Setters ###

class Member:
    def __init__(self, name):
        self.__name = name  # Private

    def say_hello(self):
        return f"Hello {self.__name}"

    def get_name(self):  # Getter
        return self.__name

    def set_name(self, new_name):  # Setter
        self.__name = new_name


one = Member("Ahmed")


# --- This is not the best way to print and change the Private
# print(one._Member__name)
# one._Member__name = "Ali"
# print(one._Member__name)


# --- This is the best way to print and change the Privat. With using the Getter and Setter functions
print(one.get_name())
one.set_name('Abbas')
print(one.get_name())

