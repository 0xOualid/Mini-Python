### Unpacking ###

def my_function(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = my_function(*numbers)
print(result)


# ================================


def my_function(fname, lname):
    print("Hello", fname, lname)

person = {"fname": "Emil", "lname": "Refsnes"}
my_function(**person)

