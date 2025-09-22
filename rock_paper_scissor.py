import random

def play():
    user = input("Enter your choice (rock, paper, scissor): ").lower()
    computer = random.choice(['rock', 'paper', 'scissor'])

    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")

    if user == computer:
        return "It's a tie!"

    # Game rules
    if is_win(user, computer):
        return "You win!"
    else:
        return "Computer wins!"

def is_win(player, opponent):
    # Return True if player wins
    return (player == "rock" and opponent == "scissor") or \
           (player == "scissor" and opponent == "paper") or \
           (player == "paper" and opponent == "rock")

while True:
    result = play()
    print(result)
    again = input("\nDo you want to play again? (y/n): ").lower()
    if again != 'y':
        print("Thanks for playing!")
        break