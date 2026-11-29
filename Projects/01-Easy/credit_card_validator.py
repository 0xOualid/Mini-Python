### Luhn Algorithm – Credit Card Validator ###

sum_odd_position = 0
sum_even_position = 0
total = 0

# 1
card_number = input("enter a cridit card #: ")
card_number = card_number.replace("-", "")
card_number = card_number.replace(" ", "")
card_number = card_number[::-1]

# 2
for x in card_number[::2]:
    sum_odd_position += int(x)

# 3
for x in card_number[1::2]:
    x = int(x) * 2

    if x >= 10:
        sum_even_position += (1 + (x % 10))
    else:
        sum_even_position += x

# 4
total = sum_odd_position + sum_even_position

# 5
if total % 10 == 0:
    print("valid")
else:
    print("invalid")

