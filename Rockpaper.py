import random
import time

def get_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "tie"
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "scissors" and computer_choice == "paper") or \
         (player_choice == "paper" and computer_choice == "rock"):
        return "player"
    else:
        return "computer"

print("--- Let's Play Rock, Paper, Scissors! 🗿📄✂ ---")
print("The rules are simple: Rock smashes Scissors, Scissors cut Paper, and Paper covers Rock.")

choices = ["rock", "paper", "scissors"]
player_score = 0
computer_score = 0

while True:
    user_move = input("\nWhat's your move? (rock, paper, or scissors): ").lower()
    
    if user_move not in choices:
        print("🤔 Hmm, that's not a valid move. Please try again.")
        continue

    computer_move = random.choice(choices)
    
    print(f"\nYou chose: {user_move.capitalize()}")
    print("Computer is thinking...")
    time.sleep(1)
    print(f"Computer chose: {computer_move.capitalize()}")

    winner = get_winner(user_move, computer_move)

    if winner == "tie":
        print("It's a draw! Let's go again.")
    elif winner == "player":
        print("Nice one! You win this round! 🎉")
        player_score += 1
    else:
        print("Ah, the computer takes this one. Better luck next time! 💻")
        computer_score += 1

    print(f"\n--- SCORE ---")
    print(f"You: {player_score} | Computer: {computer_score}")
    print("-------------")
    
    play_again = input("\nWant to play another round? (yes/no): ").lower()
    if play_again != "yes":
        print("\nThanks for playing! Hope to see you again soon. 👋")
        break