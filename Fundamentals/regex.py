### Regular Expressions ###

import re

email = input("Please Write Your Email: ")
search = re.findall(r"[A-z0-9\.]+@[A-z0-9]+\.[A-z]+", email)

my_list = []

if search != []:
    my_list.append(search)
    print(f"Email Added => {email}")

else:
   print("Invalid Email")

for email in my_list:
    print(email)

# ==============================================================================================

import re

my_web = "https://www.elzero.org:8080/category.php?article=105?name=how-to-do"

search = re.search(r"(https?)://(www)?\.?(\w+)\.(\w+):?(\d+)?/?(.+)", my_web)

print(search.group())
print(search.groups())

print(f"Protocol: {search.group(1)}")
print(f"Sub Domain: {search.group(2)}")
print(f"Domain Name: {search.group(3)}")
print(f"Top Level Domain: {search.group(4)}")
print(f"Port: {search.group(5)}")
print(f"Query String: {search.group(6)}")

