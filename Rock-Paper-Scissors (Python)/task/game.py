import random

RATING_FILE = "rating.txt"


def load_ratings(filename: str) -> dict:
    """Read ratings from file and return dict {name: score}."""
    ratings = {}
    try:
        file = open(filename, "r")
        for line in file:
            name, score = line.split()
            ratings[name] = int(score)
        file.close()
    except FileNotFoundError:
        pass
    return ratings


def build_winning_cases(options: list[str]) -> dict[str, set[str]]:
    """Build a dict where each option maps to the set of options it beats."""
    n = len(options)
    winning_cases = {}
    for i, option in enumerate(options):
        # Alle anderen Optionen in neuer Reihenfolge (nach i)
        others = options[i + 1 :] + options[:i]
        half = len(others) // 2
        # Erste Hälfte besiegt 'option'
        losers = others[half:]   # diese verliert GEGEN option
        winning_cases[option] = set(losers)
    return winning_cases


def decide_winner(user_choice: str, computer_choice: str, winning_cases: dict[str, set[str]]) -> tuple[str, str]:
    """Decide the winner of the game"""
    if user_choice == computer_choice:
        return "draw", f"There is a draw ({computer_choice})"
    elif computer_choice in winning_cases[user_choice]:
        return "win", f"Well done. The computer chose {computer_choice} and failed"
    else:
        return "loss", f"Sorry, but the computer chose {computer_choice}"


def main():
    username = input("Enter your name: ")
    print(f"Hello, {username}")

    ratings = load_ratings(RATING_FILE)
    score = ratings.get(username, 0)


    options_input = input().strip()
    if options_input == "":
        options = ["rock", "paper", "scissors"]
    else:
        options = options_input.split(",")

    winning_cases = build_winning_cases(options)
    print("Okay, let's start")

    while True:
        user_choice = input().strip()

        if user_choice == "!exit":
            print("Bye!")
            break
        elif user_choice == "!rating":
            print(f"Your rating: {score}")
        elif user_choice in options:
            computer_choice = random.choice(options)
            outcome, message = decide_winner(user_choice, computer_choice, winning_cases)
            print(message)
            if outcome == "win":
                score += 100
            elif outcome == "draw":
                score += 50
        else:
            print("Invalid input")


if __name__ == "__main__":
    main()
