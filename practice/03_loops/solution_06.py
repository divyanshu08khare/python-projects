def take_input():
    number = int(input("enter number\n").strip())
    return number

def factorial(num):
    multiplier = num-1
    factorial = num

    while(multiplier>0):
        factorial *= multiplier
        multiplier -= 1

    return factorial

number = take_input()
print(factorial(number))