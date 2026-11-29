### Rock Paper Scissors ###

import random

options = ("rock", "paper", "scissors")
winning = ("scissors", "rock", "paper")  # What each option beats

def get_winner(player, computer):
    if player == computer:
        return "tie"
    elif winning[options.index(player)] == computer:
        return "player"
    else:
        return "computer"

player_score = 0
computer_score = 0

for round_num in range(1, 4):
    print(f"\n--- Round {round_num} ---")

    player = None
    while player not in options:
        player = input("Enter a choice (rock, paper, scissors): ").lower()

    computer = random.choice(options)
    print(f"Player: {player}")
    print(f"Computer: {computer}")

    result = get_winner(player, computer)

    if result == "tie":
        print("It's a tie!")
    elif result == "player":
        player_score += 1
        print(f"You win this round! (Score — You: {player_score} | Computer: {computer_score})")
    else:
        computer_score += 1
        print(f"You lose this round! (Score — You: {player_score} | Computer: {computer_score})")

    if player_score == 2 or computer_score == 2:
        break

print("\n--- Game Over ---")
if player_score > computer_score:
    print("You win the match!")
elif computer_score > player_score:
    print("Computer wins the match!")
else:
    print("The match is a tie!")

print()
print("=== Thanks for playing! ===")

