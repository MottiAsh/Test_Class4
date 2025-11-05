import random

class RockPaperScissors:
    def __init__(self, rounds_to_win=3):
        self.choices = ["rock", "paper", "scissors"]
        self.rounds_to_win = rounds_to_win
        self.user_score = 0
        self.computer_score = 0

    def get_user_choice(self):
        self.user_choice = input("choose one of the following: 'rock' or 'scissors' or 'paper' ").lower()
        print(f'user chose: {self.user_choice}')
        return self.user_choice

    def get_computer_choice(self):
        self.computer_choice = random.choice(self.choices)
        print(f'computer chose: {self.computer_choice}')
        return self.computer_choice

    def decide_winner(self, user, computer):
        u_choice = user
        c_choice = computer
        if u_choice == c_choice:
           print(" same result - tie")
        elif (u_choice == "rock" and c_choice == "scissors") or (u_choice == "paper" and c_choice == "rock") \
              or (u_choice == "scissors" and c_choice == "paper"):
            self.user_score += 1
            return "User wins"
        else:
            self.computer_score += 1
            return "computer wins"


    def play(self):
        print(f"Welcome to Rock-Paper-Scissors! First to {self.rounds_to_win} wins.")
        while self.user_score < 3 and self.computer_score < 3:
            print(f'user score: {self.user_score}')
            print(f'computer score: {self.computer_score}')
            user_choice = self.get_user_choice()
            comp_choice = self.get_computer_choice()
            self.decide_winner(user_choice, comp_choice)
        if self.user_score == 3:
            print("Game Over! User Wins!!")
        else:
            print("Game Over! Computer Wins!!")    

# Run the game
game = RockPaperScissors(rounds_to_win=3)
game.play()