import random

# A list that stores the three possible moves in the game.
# It is used to show the options, pick the computer's move, and check the player's input.
choices = ["rock", "paper", "scissors"]


def show_choices():
    """Purpose: Loop through the choices list and print each option for the player."""
    print("Your options are:")
    for choice in choices:
        print("-", choice)
    print()


def get_computer_choice():
    """Purpose: Randomly pick one item from the choices list as the computer's move."""
    return random.choice(choices)


def determine_winner(player, computer):
    """Purpose: Compare the player's move and the computer's move and
    return "tie", "player", or "computer" depending on who won."""
    if player == computer:
        return "tie"
    # Each key beats the value it is paired with (rock beats scissors, etc.)
    wins_against = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    if wins_against[player] == computer:
        return "player"
    return "computer"


def play():
    """Purpose: Run the main game loop. It asks the player for a move,
    gets the computer's move, shows the result, and keeps score until
    the player types 'quit'."""
    print("Rock, Paper, Scissors!")
    print("Type 'quit' to exit.\n")

    # Use the for loop function to display every option in the list
    show_choices()

    player_score = 0
    computer_score = 0

    while True:
        player = input("Your choice (rock/paper/scissors): ").strip().lower()

        # End the game and show the final score
        if player == "quit":
            print(f"\nFinal Score — You: {player_score} | Computer: {computer_score}")
            break

        # Check the player's input against the choices list
        if player not in choices:
            print("Invalid choice. Try again.\n")
            continue

        computer = get_computer_choice()
        print(f"Computer chose: {computer}")

        result = determine_winner(player, computer)

        # Show who won the round and update the score
        if result == "tie":
            print("It's a tie!\n")
        elif result == "player":
            print("You win!\n")
            player_score += 1
        else:
            print("Computer wins!\n")
            computer_score += 1

        print(f"Score — You: {player_score} | Computer: {computer_score}\n")


# Only start the game when this file is run directly
if __name__ == "__main__":
    play()