import random
game_option = ['rock','scissors','paper']
global user_score
user_score = 0 
global computer_score
computer_score = 0 

def get_user_choise():
    user_choice = input("choose one of the following: 'rock' or 'scissors' or 'paper' ").lower()
    print(f'user chose: {user_choice}')
    return user_choice

def get_computer_choice():
    computer_choice = random.choice(game_option)
    print(f'computer chose: {computer_choice}')
    return computer_choice


def decide_winner(user_choice,computer_choice):
    u_choice = user_choice
    c_choice = computer_choice
    if u_choice == computer_choice:
        print(" same result - tie")
    elif (u_choice == "rock" and c_choice == "scissors") or (u_choice == "paper" and c_choice == "rock") \
             or (u_choice == "scissors" and c_choice == "paper"):
            global user_score
            user_score += 1
            return "User wins"
    else:
        global computer_score
        computer_score += 1
        return "computer wins"
    

while user_score < 3 and computer_score < 3:
    print(f'user score: {user_score}')
    print(f'computer score: {computer_score}')
    decide_winner(get_user_choise(),get_computer_choice())

if user_score == 3:
     print('user wins')
else:
     print("computer wins")