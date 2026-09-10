def take_input():
    input_number = int(input("enter number\n"))
    return input_number

def check_prime(number):
    flag = False
    for num in range(2,number):
        if number%num == 0:
            flag = True
        else: 
            continue

    print("Not Prime") if flag == True else print("Prime")

number = take_input()
check_prime(number)