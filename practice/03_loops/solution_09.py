items = ["apple", "banana", "orange", "apple", "mango"]

for i in range(len(items)):
    for j in range(i+1, len(items)):
        if items[j] == items[i]:
            print(f"{items[j]} is duplicate")
            break

