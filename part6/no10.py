#multithreading = Multitasking
#

import time
import threading


def walk_dog(first):
    time.sleep(8)
    print(f"You completed walking the dog {first}")

def take_out_the_trash():
    time.sleep(4)
    print("You took out the trash ")

def get_the_mail():
    time.sleep(2)
    print("You got the mail ")

chore1 = threading.Thread(target=walk_dog, args=("Scooby",)) # ',' for passing as tuple
chore1.start()                                                #can add another touple VARIANLE

chore2 = threading.Thread(target=take_out_the_trash)
chore2.start()

chore3 = threading.Thread(target=get_the_mail)
chore3.start()

chore1.join() #to wait completing all task have join the go next
chore2.join()
chore3.join()

print("All chores are completed")

