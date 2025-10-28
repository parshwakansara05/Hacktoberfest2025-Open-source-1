import random

def get_range_for_difficulty(level):
    """Return (max_number, max_attempts) for a difficulty level."""
    if level == '1':   # Easy
        return 50, 10
    elif level == '2': # Medium
        return 100, 8
    elif level == '3': # Hard
        return 200, 6
    else:              # Default to medium
        return 100, 8

def get_user_guess(prompt, low, high):
    """Safely read an integer guess from the user within [low, high]."""
    while True:
        try:
            val = int(input(prompt))
            if val < low or val > high:
                print(f"Please enter a number between {low} and {high}.")
                continue
            return val
        except ValueError:
            print("That's not a valid integer. Try again.")

def play_game():
    print("=== Guess the Number ===")
    print("Choose difficulty: 1) Easy  2) Medium  3) Hard")
    difficulty = input("Enter 1, 2 or 3: ").strip()
    max_num, max_attempts = get_range_for_difficulty(difficulty)
    secret = random.randint(1, max_num)

    print(f"\nI've picked a number between 1 and {max_num}.")
    print(f"You have {max_attempts} attempts to guess it.\n")

    attempts = 0
    while attempts < max_attempts:
        attempts += 1
        guess = get_user_guess(f"Attempt {attempts}/{max_attempts} — your guess: ", 1, max_num)

        if guess == secret:
            print(f"Correct! You guessed the number in {attempts} attempt{'s' if attempts>1 else ''}.\n")
            break
        elif guess < secret:
            print("Too low.")
        else:
            print("Too high.")

        remaining = max_attempts - attempts
        if remaining:
            print(f"You have {remaining} attempt{'s' if remaining>1 else ''} left.\n")
        else:
            print("\nNo attempts left.")
            print(f"The number was: {secret}\n")

def main():
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again not in ('y', 'yes'):
            print("Thanks for playing. Goodbye!")
            break
        print()

if __name__ == "__main__":
    main()
