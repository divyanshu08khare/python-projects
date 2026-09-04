def take_input():
    n = int(input("tell n\n"))
    return n

n = take_input()

sum = 0
for number in range(n+1):
    if (number%2 == 0):
        sum += number
    else:
        continue

print(f"sum of all even numbers upto {n} is {sum}")