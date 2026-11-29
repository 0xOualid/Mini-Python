### Loop and Zip ###

my_list = ["A", 1, "B", 2]
my_tuple = ("A", 1, "B", 2)
my_dict = {"A": 1, "B": 2}

py_zip = zip(my_list, my_tuple, my_dict)

# The loop is take the range of the small collection
for item1, item2, item3 in py_zip:
    print(f"this is a list => {my_list}")
    print(f"this is a tuple => {my_tuple}")
    print(f"this is a dict => {item3}: {my_dict[item3]}")

