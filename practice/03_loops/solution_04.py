def take_input():
    mySting = input("enter the string\n").strip()
    return mySting

def reverse_string(str):
    while(len(str)):
        print(str[(len(str)-1)], end = "")
        str = str[:-1]

myString = take_input()
reverse_string(myString)