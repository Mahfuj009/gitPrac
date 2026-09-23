#Python slot machine
import random


def spin_row():
    symbols=['😘','🥶','😓','🤨']
    results=[]
    #for symbol in range(3):
     #   results.append(random.choice(symbols))
    #return results

    return [random.choice(symbols) for _ in range(3)]
def print_row(row):
    print("****************************************")
    print(" | ".join(row))
def get_payout(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '😘':
            return bet*3
        elif row[0]=='🥶':
            return bet*5
        elif row[0]=='😓':
            return bet*10
        elif row == '🤨':
            return bet*20
    else:
        return 0
        #print("Sorry, You lost ") USELESS




def main():
    balance = 100

    print("****************************************")
    print("Welcome to python Slots")
    print("Symbol 😘🥶😓🤨 ")
    print("*******************************************")
    while balance >0 :
        print(f"Your current balance is {balance}")

        bet = input("Place your bet amount ")
        if not bet.isdigit():
            print("Please enter a valid number ")
            continue
        bet = int(bet)
        if bet> balance:
            print("Insufficient funds ")
            continue
        if bet<= 0:
            print("Bet must be greater than 0 ")
            continue
        balance-=bet
        row = spin_row()
        print("Spinning___")
        print_row(row)
        payout = get_payout(row,bet)
        if payout > 0:
            print(f"You won {payout}")
        else:
            print("sORRY YOU LOST")
        play_again= input("Play again y/n : ").lower()
        if play_again == 'n':
            break
    print("********************************")
    print(f"Game Over\nYour final balance is {balance}")
if __name__ == '__main__':
     main()

