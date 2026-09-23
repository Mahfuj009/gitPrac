#instead of many elif statements

def day_of_week(day):
    match day :
        case 1 :
            return "It is Sunday"
        case 2:
            return "It is monday"
        case 3:
            return
        case _: # if no cases
            return "Not valid"
print(day_of_week(5))

def is_weekend(day):
    match day:
        case "Sunday":
            return True
        case "Monday"| "Tuesday"|"Wednesday"|"Thursday":
            return False
        case _:
            return False
print(is_weekend("Tuesday"))