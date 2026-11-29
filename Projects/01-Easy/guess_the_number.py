### Guess The Number ###

print(
"""
+================================+
| Welcome to my game, muggle!    |
| Enter an integer number        |
| and guess what number I've     |
| picked for you.                |
| So, what is the secret number? |
+================================+
""")

secret_number = 16
guess = int(input("Guess my number or you will stuck in my loop: "))

while guess != secret_number:
   if guess != secret_number:
      guess = int(input("Ha ha! You're stuck in my loop! \nGuess again: "))

   else:
      print("Well done, muggle! You are free now.")

