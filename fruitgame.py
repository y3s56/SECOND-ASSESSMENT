import random
# i use gen ai to generate the code lines in this game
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

   
   
   
    import tkinter as tk
import random

class FruitGameGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🍉 Fruit Guessing Game")
        self.root.geometry("400x400")
        self.root.config(bg="#fff3b0")

        # List of fruits
        self.fruits = ["apple", "banana", "cherry", "mango", "orange", "pear", "grape", "kiwi"]
        self.score = 0

        # Title label
        self.title_label = tk.Label(root, text="🎯 Guess the Next Fruit!",
                                    font=("Arial", 18, "bold"), bg="#fff3b0")
        self.title_label.pack(pady=15)

        # Instruction label
        self.instruction = tk.Label(root, text="Click the fruit you think will be chosen:",
                                    font=("Arial", 12), bg="#fff3b0")
        self.instruction.pack(pady=5)

        # Frame for fruit buttons
        self.button_frame = tk.Frame(root, bg="#fff3b0")
        self.button_frame.pack(pady=10)

        # Create buttons for each fruit
        for fruit in self.fruits:
            btn = tk.Button(self.button_frame, text=fruit.title(),
                            font=("Arial", 12, "bold"), width=10,
                            bg="#ffcb69", activebackground="#f4a261",
                            command=lambda f=fruit: self.check_guess(f))
            btn.pack(pady=3)

        # Result label
        self.result_label = tk.Label(root, text="", font=("Arial", 14),
                                     bg="#fff3b0", fg="black")
        self.result_label.pack(pady=15)

        # Score label
        self.score_label = tk.Label(root, text="Score: 0",
                                    font=("Arial", 14, "bold"), bg="#fff3b0", fg="#bc6c25")
        self.score_label.pack()

        # Quit button
        self.quit_btn = tk.Button(root, text="Quit", font=("Arial", 12, "bold"),
                                  bg="#d62828", fg="white", command=root.quit)
        self.quit_btn.pack(pady=10)

    def check_guess(self, guess):
        chosen = random.choice(self.fruits)
        if guess == chosen:
            self.score += 1
            self.result_label.config(text=f"✅ Correct! It was {chosen.title()}!", fg="green")
        else:
            self.result_label.config(text=f"❌ Wrong! It was {chosen.title()}.", fg="red")
        self.score_label.config(text=f"Score: {self.score}")

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = FruitGameGUI(root)
    root.mainloop()

    from PIL import Image, ImageTk
import os

# to load images
def load_images(self):
    self.images = {}
    for fruit in self.fruits:
        path = os.path.join("images", f"{fruit}.png")
        if os.path.exists(path):
            img = Image.open(path).resize((70, 70))
            self.images[fruit] = ImageTk.PhotoImage(img)
        else:
            print(f"⚠️ Missing image: {path}")
            self.load_images()
            for fruit in self.fruits:img = self.images.get(fruit)
    if img:
        btn = tk.Button(self.button_frame, image=img, text=fruit.title(),
                        compound="top", font=("Arial", 10, "bold"),
                        bg="#3b0717", activebackground="#11e86e",
                        command=lambda f=fruit: self.check_guess(f))
        btn.pack(pady=3)

        