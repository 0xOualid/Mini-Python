### Docstring ###

def add_func(a, b):
    """
    Sum two numbers and return the result.

    Args:
        a (int): The first number.
        b (int): The second number.

    Returns:
        int: The sum of a and b.
    """
    return a + b

print(add_func.__doc__)  # Shows only the docstring

help(add_func)  # Shows the full documentation

print(add_func(1313, 1313))  # Call the func

