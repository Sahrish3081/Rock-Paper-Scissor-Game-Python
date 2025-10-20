import random as rnd
from getpass import getpass  # for secret input in 2-player mode

def single_player():
    player = input("Enter your choice (rock, paper, scissor): ").lower()
    options = ["rock", "paper", "scissor"]
    computer = rnd.choice(options)

    print(f"\nYou chose: {player}")
    print(f"Computer chose: {computer}\n")

    if player == computer:
        return "It's a tie! 😐"
    elif (player == "rock" and computer == "scissor") or \
         (player == "paper" and computer == "rock") or  \
         (player == "rock" and computer == "paper") or \
         (player == "scissor" and computer == "paper"):
        return "🎉 You Won! 🤩"
    elif player in options:
        return "💻 Computer Won! Better luck next time!"
    else:
        return "❌ Invalid input! Please enter rock, paper, or scissor."

def two_player():
    print("\n🎮 Rock Paper Scissors — Two Player Mode 🎮")

    player1 = getpass("Player 1, enter your choice (rock, paper, scissor): ").lower()
    player2 = getpass("Player 2, enter your choice (rock, paper, scissor): ").lower()

    print("\n--- Result ---")

    if player1 == player2:
        return "It's a tie! 😐"
    elif (player1 == "rock" and player2 == "scissor") or \
         (player1 == "paper" and player2 == "rock") or \
         (player1 == "rock" and player2 == "paper") or \
         (player1 == "scissor" and player2 == "paper"):
        return "🎉 Player 1 Wins! 🤩"
    elif player1 in ["rock", "paper", "scissor"] and player2 in ["rock", "paper", "scissor"]:
        return "🏆 Player 2 Wins! 💥"
    else:
        return "❌ Invalid input! Please enter rock, paper, or scissor."

# --- Main Menu ---
print("🎯 Welcome to Rock–Paper–Scissors Game 🎯")
print("1. Play with Computer")
print("2. Play with Another Player")

choice = input("Choose an option (1 or 2): ")

if choice == "1":
    print("\n" + single_player())
elif choice == "2":
    print("\n" + two_player())
else:
    print("❌ Invalid selection! Please restart and choose 1 or 2.")
