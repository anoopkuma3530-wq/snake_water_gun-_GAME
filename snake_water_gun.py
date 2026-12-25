import random

CHOICES = {
    "s": "Snake",
    "w": "Water",
    "g": "Gun",
}
WIN_CONDITIONS = {
    ("s", "w"): "Snake drinks the water!",
    ("w", "g"): "Water ruins the gun!",
    ("g", "s"): "Gun shoots the snake!",
}
def get_winner(player: str, computer: str) -> tuple[str, str]:
    if player == computer:
        return "draw", "Both chose the same option."
    if (player, computer) in WIN_CONDITIONS:
        return "win", WIN_CONDITIONS[(player, computer)]
    return "loss", WIN_CONDITIONS[(computer, player)]
def play_game(rounds: int = 5) -> None:
    print("=== Water Snake Gun ===")
    print("Enter 's' for Snake, 'w' for Water, 'g' for Gun, or 'q' to quit.\n")

    player_score = 0
    computer_score = 0
    draws = 0

    for round_num in range(1, rounds + 1):
        while True:
            user_input = input(f"Round {round_num}/{rounds} - Your choice (s/w/g): ").strip().lower()
            if user_input == "q":
                print("\nGame exited early.")
                break
            if user_input in CHOICES:
                break
            print("Invalid input. Please enter 's', 'w', 'g', or 'q'.")

        if user_input == "q":
            break

        computer_choice = random.choice(list(CHOICES.keys()))
        outcome, reason = get_winner(user_input, computer_choice)

        print(f"You chose {CHOICES[user_input]} | Computer chose {CHOICES[computer_choice]}")

        if outcome == "win":
            player_score += 1
            print(f"You win this round! ({reason})\n")
        elif outcome == "loss":
            computer_score += 1
            print(f"Computer wins this round! ({reason})\n")
        else:
            draws += 1
            print(f"It's a draw! ({reason})\n")

    print("--- Final Score ---")
    print(f"You: {player_score} | Computer: {computer_score} | Draws: {draws}")
    if player_score > computer_score:
        print("Overall Winner: You!")
    elif computer_score > player_score:
        print("Overall Winner: Computer!")
    else:
        print("Overall Result: Tie!")
if __name__ == "__main__":
    play_game(rounds=5)