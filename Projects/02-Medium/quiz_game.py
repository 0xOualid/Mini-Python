### Quiz Game ###

questions = (
    "What is the chemical symbol for gold?: ",
    "How many planets are in our solar system?: ",
    "What is the speed of light (approximately)?: ",
    "Which organ produces insulin?: ",
    "What is the hardest natural substance on Earth?: ",
    "How many chromosomes do humans have?: ",
    "Which planet has the most moons?: ",
    "What gas do plants absorb during photosynthesis?: ",
    "What is the powerhouse of the cell?: ",
    "At what temperature does water boil at sea level (°C)?: ",
)

options = (
    ("A. Go", "B. Gd", "C. Au", "D. Ag"),
    ("A. 7", "B. 8", "C. 9", "D. 10"),
    ("A. 300,000 km/s", "B. 150,000 km/s", "C. 450,000 km/s", "D. 200,000 km/s"),
    ("A. Liver", "B. Kidney", "C. Pancreas", "D. Stomach"),
    ("A. Platinum", "B. Iron", "C. Quartz", "D. Diamond"),
    ("A. 23", "B. 44", "C. 46", "D. 48"),
    ("A. Jupiter", "B. Saturn", "C. Uranus", "D. Neptune"),
    ("A. Oxygen", "B. Nitrogen", "C. Carbon dioxide", "D. Helium"),
    ("A. Nucleus", "B. Ribosome", "C. Golgi body", "D. Mitochondria"),
    ("A. 90", "B. 95", "C. 100", "D. 105"),
)

answers = ("C", "B", "A", "C", "D", "C", "B", "C", "D", "C")
guesses = []
score = 0

for question_num, question in enumerate(questions):
    print("----------------------")
    print(f"Question {question_num}: ", end="")
    print(question)

    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").strip().upper()
    guesses.append(guess)

    if guess == answers[question_num]:
        score += 1
        print("=== CORRECT! ===")
    else:
        print("=== INCORRECT! ===")
        print(f"{answers[question_num]} is the correct answer")

print("----------------------")
print("       RESULTS        ")
print("----------------------")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")

