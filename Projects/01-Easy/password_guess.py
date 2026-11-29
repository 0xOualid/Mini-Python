### Password Guesser ###

attemps = 3
password = "password123"

your_pass = input("Enter your password: \n### ")

while your_pass != password: 
    attemps -= 1 
    print(f"Wrong password, {"last" if attemps == 0 else attemps} chance left!")
    your_pass = input("Enter your password: \n### ")
    

    if attemps == 0 and your_pass != password:
        print("All attemps is finished!")
        break

else:
    print("Correct password!")

