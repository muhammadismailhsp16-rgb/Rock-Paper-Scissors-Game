
import random

print("===== ROCK PAPER SCISSORS GAME =====")

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

while True:

    user = input("\nEnter rock, paper, scissors or quit: ").lower()

    if user == "quit":
        print("Game Over!")
        break

    if user not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)

    print("Your choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("It's a Draw!")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):

        print("You Win!")
        user_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("Your Score:", user_score)
    print("Computer Score:", computer_score)

print("\n===== FINAL SCORE =====")
print("Your Score:", user_score)
print("Computer Score:", computer_score)
print("Thanks for Playing!")
