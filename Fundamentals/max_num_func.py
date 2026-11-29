### Maximum Number Function ###

def my_function(*numbers):
    if len(numbers) == 0:
        return None
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

print(my_function(3, 7, 2, 9, 1))


# ================================================================


def my_function(numbers):
    if len(numbers) == 0:
        return None
    
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num


numbers = []

while True:
    user_input = int(input("Enter a number (0 to stop): "))
    if user_input == 0:
        break
    numbers.append(user_input)

result = my_function(numbers)

if result is not None:
    print(f"The maximum number is: {result}")
else:
    print("No numbers were entered.")

