import random

def fruit_game():
    fruits = ["apple", "banana", "cherry", "mango", "orange", "pear", "grape", "kiwi"]
    score = 0

    print("🍓 Welcome to the Fruit Guessing Game!")
    print("Try to guess which fruit the system will choose.\n")

    while True:
        guess = input(f"Guess a fruit {fruits}: ").strip().lower()
        if guess not in fruits:
            print("❌ Invalid fruit. Try again.")
            continue

        chosen = random.choice(fruits)
        if guess == chosen:
            score += 1
            print(f"✅ Correct! It was {chosen}. Your score is {score}.\n")
        else:
            print(f"❌ Wrong! It was {chosen}. Your score is {score}.\n")

        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print(f"🎉 Final Score: {score}. Thanks for playing!")
            break

if __name__ == "__main__":
    fruit_game()