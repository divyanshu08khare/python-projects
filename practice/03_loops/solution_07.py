def check_input(num):
    if(num>0 and num<11):
        return True
    else:
        return False


def take_input():
    result = False
    while(not result):
        number = int(input("enter number\n").strip())
        result = check_input(number)

    print(f"accepted input is {number}")

take_input()