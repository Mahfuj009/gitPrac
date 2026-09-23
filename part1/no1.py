
#Simple CALCULATOR


operator = input('Enter an operator : ')
num1=float(input("Enter num 1 "))
num2=float(input("enter num 2 "))
if operator=="+":
    result=num2+num1
    print("result is ", round(result, 4))
elif operator=="-":
    result=num1-num2
    print("result is ", round(result, 4))
elif operator=="*":
    result=num1*num2
    print("result is ", round(result, 4))
elif operator=="/":
    result=num1/num2
    print("result is ", round(result, 4))
else: print(f"{operator} is not a valid operator")



