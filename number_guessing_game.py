import random

def play_game():
    secret = random.randint(1, 100)
    attempts = 0
    limit = 7
    print("\\nNUMBER GUESSING GAME")
    print(f"Guess a number from 1 to 100. You have {limit} valid attempts.")
    while attempts < limit:
        try:
            guess = int(input(f"Attempt {attempts+1}/{limit}: ").strip())
        except ValueError:
            print("Enter a whole number.")
            continue
        if not 1 <= guess <= 100:
            print("Choose a number from 1 to 100.")
            continue
        attempts += 1
        if guess == secret:
            score = (limit - attempts + 1) * 10
            print(f"Correct in {attempts} attempts! Score: {score}")
            return score
        print("Too low. Try higher." if guess < secret else "Too high. Try lower.")
    print(f"Game over. The number was {secret}. Score: 0")
    return 0

if __name__ == "__main__":
    play_game()
