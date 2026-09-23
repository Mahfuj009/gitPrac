

def deposit():
    amount = float(input("Enter amount "))
    if amount>0:
        return amount
    else:
        print("Not valid")
        return 0

def withdraw(total):
    amount = float(input("Enter the amount you want to withdraw : "))
    if amount <= total and amount>0:

        return amount
    else:
        print("Not valid")
        return 0
def main():
    print("____BSL Bank Limited_____")
    total = 0

    while True:
        print("1.Blance\n2.Deposit\n3.Withdraw\n4.Exit\n")
        number = int(input(""))
        if number ==1 :
            print("Your balance is : ", total)
        elif number==2:
            total = total + deposit()
        elif number==3:
             total -= withdraw(total)
        elif number == 4:
            return 0
        else:
            print("Enter valid number : ")


if __name__ == "__main__":
    main()