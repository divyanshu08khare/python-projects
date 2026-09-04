def take_input():
    number = int(input("Enter the number\n"))
    return number

def table(num):
    for i in range(1,11):
        if(i==5):
            continue
        print(f"{num} * {i} = {num*i}\n")

number = take_input()
table(number)