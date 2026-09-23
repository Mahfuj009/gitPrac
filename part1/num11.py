import time

#time.sleep(3)
#print("3s is gone ")

my_time = int(input("Enter time in second "))

for x in range(my_time,0,-1):
        second = x%60
        minute = int((x/60)%60)
        hour = int( x/3600)
        print(f"Time {hour}:{minute:02}:{second:02}")
        time.sleep(1)