#python quiz game
questions=("a",'b','c','d')
options=(('1','2','3','4'),('0','2','3','4'),('1','2','3','4'),('1','2','3','4'))
answers=("2",'3','4','1')
guesses=[]
score=0
question_num = 0
for question in questions:
    print("-------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess=input("Enter (1,2,3,4) ")
    if guess==answers[question_num]:
        score+=1
        print("CORRECT!")
    else:
        print("INCORRECT")
    guesses.append(guess)
    question_num += 1
print(f"Your score is {score}")


