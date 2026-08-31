def take_input():
    password = input("Enter your password\n")
    return password

password = take_input()

if(len(password) < 6):
    print("your password is weak")
elif(len(password)>=6 and len(password)<=10):
    print("your password is medium]")
else:
    print("your password is strong")