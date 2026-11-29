### Life Details Calculator ###

age = int(input("What is your age: "))

months =  age * 12
weeks = months * 4
days = weeks * 7
hours = days * 24
minutes = hours * 60
seconds = minutes * 60 

print("You lived for: ")
print(f"{months:,} Months. \n{weeks:,} Weeks. \n{days:,} Days. \n{hours:,} Hours. \n{minutes:,} Minutes. \n{seconds:,} Seconds.")

