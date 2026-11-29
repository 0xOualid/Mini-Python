### Slots Machine ###

import random


def spin_row():
    symbols = ["🍒", "🍉", "🍋", "🔔", "⭐"]
    return [random.choice(symbols) for _ in range(3)]


def print_row(row):
    print("=================")
    print(" | ".join(row))
    print("=================")


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        match row[0]:
            case "🍒":
                return bet * 2
            case "🍉":
                return bet * 4
            case "🍋":
                return bet * 6
            case "🔔":
                return bet * 8
            case "⭐":
                return bet * 10
    return 0


def main():
    balance = 500

    print("==============================")
    print("Welcome to the slots machine!")
    print("🍒 🍉 🍋 🔔 ⭐")
    print("==============================")

    while balance > 0:
        print(f"Your current balance is: ${balance}")

        print("==============================")
        bet = input("## Enter your bet amount: ")
        print("==============================")

        if not bet.isdigit():
            print("Please enter a valid number!")
            continue

        bet = int(bet)

        if bet > balance:
            print("Insufficient funds!")
            continue

        if bet < 10:
            print("Bet can't be less than 10")
            continue

        balance -= bet

        spin = spin_row()
        print("Spinning...")
        print_row(spin)

        payout = get_payout(spin, bet)

        if payout > 0:
            print(f"You won ${payout}!")
        else:
            print("Sorry, you lost this round.")

        balance += payout

        play_again = input("Do you want to spin again? (Y/N): ").upper()

        if play_again == "N":
            break

    print("====================================================")
    print(f"Game over!\nYour final balance is: ${balance}")
    print("====================================================")


if __name__ == "__main__":
    main()

