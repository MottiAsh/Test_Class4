import random

class RockPaperScissors:
    def __init__(self, rounds_to_win=3):
        self.choices = ["rock", "paper", "scissors"]
        self.rounds_to_win = rounds_to_win
        self.user_score = 0
        self.computer_score = 0

    def get_computer_choice(self):
        return random.choice(self.choices)

    def get_user_choice(self):
        choice = input("Choose rock, paper, or scissors: ").lower()
        while choice not in self.choices:
            choice = input("Invalid choice. Please choose rock, paper, or scissors: ").lower()
        return choice

    def decide_winner(self, user, computer):
        if user == computer:
            return "tie"
        elif (user == "rock" and computer == "scissors") \
             or (user == "paper" and computer == "rock") \
             or (user == "scissors" and computer == "paper"):
            self.user_score += 1
            return "user"
        else:
            self.computer_score += 1
            return "computer"

    def play(self):
        print(f"Welcome to Rock-Paper-Scissors! First to {self.rounds_to_win} wins.")
        while self.user_score < self.rounds_to_win and self.computer_score < self.rounds_to_win:
            user_choice = self.get_user_choice()
            computer_choice = self.get_computer_choice()
            print(f"Computer chose {computer_choice}")

            winner = self.decide_winner(user_choice, computer_choice)

            if winner == "tie":
                print("It's a tie!")
            elif winner == "user":
                print("You win this round!")
            else:
                print("Computer wins this round!")

            print(f"Score → You: {self.user_score} | Computer: {self.computer_score}\n")

        if self.user_score > self.computer_score:
            print("🎉 Congratulations, you win the game!")
        else:
            print("💻 Computer wins the game!")

# Run the game
game = RockPaperScissors(rounds_to_win=3)
game.play()