import random

def play_game():
    choices = ["rock", "paper", "scissors"]

    print("--- Rock, Paper, Scissors ---")
    
    while True:
        # Get user input
        user_choice = input("\nType Rock, Paper, or Scissors (or 'q' to quit): ").lower()

        # Check if user wants to quit
        if user_choice == 'q':
            print("Thanks for playing!")
            break

        # Validate input
        if user_choice not in choices:
            print("Invalid input. Please type rock, paper, or scissors.")
            continue

        # Computer makes a random choice
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")

        # Determine the winner
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("You Win! 🎉")
        else:
            print("You Lose! 😔")

# Run the game
if __name__ == "__main__":
    play_game()