import random

#print(help(random))
number = random.randint(1,5)
print(number)
low = 1
high = 100
number = random.randint(low,high)
print(number)

options=('rock','paper','scissors')
option = random.choice(options)
print(option)

cards=['2','3','4','5','q','j','k']
random.shuffle(cards)
print(cards)

#number guessing game
lowest_num = 1
highest_num = 10
answer = random.randint(lowest_num,highest_num)
guesses=0
is_running = True

print("Python Number Guessing Game ")
print(f"Select a number between {lowest_num} and {highest_num}")

while is_running:
    guess=input("Enter your guess : ")
    if guess.isdigit():
        guess=int(guess)
        guesses+=1

        if guess<lowest_num or guess>highest_num:
            print("Number is out of range ")
        elif guess != answer:
            print("Wrong Try again ")
        else:
            print(f"Correct ! ")
            print(f"Number of guesses is {guess}")
            is_running=False
    else:
        print(f"Invalid guess\nEnter a number between {lowest_num} and {highest_num}")
















