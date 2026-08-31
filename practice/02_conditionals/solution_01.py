def take_input():
    user_input = int(input("Enter your age!\n"))
    return user_input

def categorize(age):
    if age<13:
        print("You come under children category")
    elif age>12 and age<20:
        print("You are a teenager")
    elif age<60:
        print("You are an adult")
    else:
        print("You are a senior citizen")
user_input = take_input()
categorize(user_input)