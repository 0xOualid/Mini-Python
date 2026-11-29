### Maximum Number ###

max_num = None

while True:
    num = int(input("Enter numbers or choose 0 to stop: "))
    
    if num == 0:
        break
    
    if max_num is None or num > max_num:
        max_num = num

if max_num is None:
    print("No numbers were entered.")
else:
    print(f"The max number is: {max_num}")

