import random

options = ("rock","paper","scissors")


running = True
while running:
    player = None
    computer = random.choice(options)
    player = input("Enter a choice ").lower()
    while player not in options:
        player = input("Enter a valid choice ")

    if player in options:
        if player == computer:
            print("It is a tie")
        if player == "rock" and computer == "scissors":
            print("You win")
        elif player == "paper" and computer == "rock":
            print("You win")
        elif player == "scissors" and computer == "paper":
            print("You win")
        else:
            print('You lose')
    print(f"Player : {player}\nComputer : {computer}")
    if not input("Play again y or n :  ").lower()=='y' :
        running=False



print("Good bye")