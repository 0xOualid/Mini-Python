### Magic Methods ###

class skill:
    def __init__(self):
        self.skills = ["C++", "HTML", "JS"]

    def __str__(self):
        return f"This is may skills: {self.skills}"
    
    def __len__(self):
        return len(self.skills)

person1 = skill()

print(person1)
print(len(person1))  # It didn't work without the `__len__` function

person1.skills.append("PHP")
person1.skills.append("MySQL")

print(len(person1))

