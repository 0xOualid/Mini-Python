### Match Case ###

day = input("- Enter a day: ").strip().capitalize()

def is_weekend(day):
    match day:
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return False
        case "Saturday" | "Sunday":
            return True
        case _:
            return "Error"

match is_weekend(day):
    case False:
        print(f"\n# {day} is not a weekend.")
    case True:
        print(f"\n# {day} is a weekend.")
    case _:
        print(f"\n# {day} is not a day!")

