### OOP Start ###

class Member:
    users_num = 0
    not_allowed_names = ["Hell", "Divel", "Kill"]

    @classmethod
    def users_count(cls):
        return f"We have {cls.users_num} users in our system!"

    @staticmethod
    def say_hello():
        print("Hello from static method :)")

    def __init__(self, first_name, middle_name, last_name, gender):
        self.fname = first_name
        self.mname = middle_name
        self.lname = last_name
        self.gen = gender
        Member.users_num += 1  # Count members number
       
    def full_name(self):
        if self.fname in Member.not_allowed_names or \
        self.mname in Member.not_allowed_names or \
        self.lname in Member.not_allowed_names:
            raise ValueError("Name Not Allowed!")
        
        else:
            return f"{self.fname} {self.mname} {self.lname}"
    
    def name_with_title(self):
        if self.gen == "Male":
            return f"Hello Mr {self.fname}"
        elif self.gen == "Female":
            return f"Hello Miss {self.fname}"
        else:
            return f"Hello {self.fname}"

    def all_info(self):
        return f"{self.name_with_title()}, your full name is: {self.full_name()}"        


member_one = Member("Osama", "Mohamed", "Elsayed", "Male")
member_two = Member("Ahmed", "Ali", "Mahmoud", "Male")
member_three = Member("Mona", "Ali", "Mahmoud", "Female")
member_four = Member("Divel", "Mr", "Hell", "Discord")


print(member_one.full_name())
print(member_one.name_with_title())
print(member_two.all_info())
# print(member_four.full_name())  # It rais an error
print(Member.users_num)

Member.say_hello()
print(Member.users_count())

