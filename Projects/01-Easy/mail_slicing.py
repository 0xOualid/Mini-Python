### Email Slicing ###

name = input("what's your name : ").strip().lower()
email = input("what's your email : ").strip().lower()

username =  email[:email.index("@")].strip().lower()
website = email[email.index("@") + 1:].strip().lower()

print(f"Hello {name} your email is {email}")
print(f"Your username is {username} \nYour website is {website}")

