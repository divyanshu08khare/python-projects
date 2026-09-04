numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]

def check_positive(num):
    count = 0
    for n in range(len(num)):
        if(num[n]<0):
            continue
        else:
            count += 1

    return count

result = check_positive(numbers)
print(f"there are {result} positive numbers in this list")