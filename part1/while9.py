###

principal=0
interest_rate=0
time=0

while principal<=0:
     principal=float(input("Enter the principal amount "))
     if principal <=0:
         print("Principal can not be less than or equal to zero")
while interest_rate<0:
     interest_rate=float(input("Enter the the interest rate "))
     if interest_rate<=0:
         print("Interest rate can not be less than or equal to zero")
while True:
    time=int(input("Enter the number of years "))
    if time<=0:
        print("Can not be less than or equal to zero ")
    else:
        break
final_amount=principal * pow((1+interest_rate/100),time)
print(principal)
print(interest_rate)
print(time)
print(f"The final amount is $ {final_amount:.2f}")