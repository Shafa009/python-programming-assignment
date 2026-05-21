# rock_paper_scissors.py - Client 09
import random

def play():
    print("[ GAME TERMINAL ]")
    print("Welcome to Rock, Paper, Scissors Game!")
    
    # List of available options
    game_options = ["rock", "paper", "scissors"]
    
    while True:
        # Get input from the user
        current_choice = input("Enter rock, paper, or scissors (or type 'quit' to end): ").lower().strip()
        
        if current_choice == 'quit':
            print("Thanks for playing!")
            break
            
        if current_choice not in game_options:
            print("Invalid selection. Please choose rock, paper, or scissors.")
            continue
            
        # Computer makes a random selection
        computer_choice = random.choice(game_options)
        print("Computer chose: " + computer_choice)
        
        # Determine the winner using basic if/else rules
        if current_choice == computer_choice:
            print("It's a tie match!")
        elif current_choice == "rock" and computer_choice == "scissors":
            print("You win! Rock beats scissors.")
        elif current_choice == "scissors" and computer_choice == "paper":
            print("You win! Scissors beats paper.")
        elif current_choice == "paper" and computer_choice == "rock":
            print("You win! Paper beats rock.")
        else:
            print("Computer wins this round!")
        print("[ GAME TERMINAL ]\n")

if __name__ == '__main__':
    play()
