tea_varieties = ["herbal", "oolong", "mint", "green"]

#slicing in list


print(tea_varieties[1:])
tea_varieties[0:1] = ["lemon"]
print(tea_varieties)
tea_varieties[1:3] = ["white"]
print(tea_varieties)

tea_varieties[1:1] = ["test1", "test2"]
print(tea_varieties)

tea_varieties[1:3] = []
print(tea_varieties[-1])
tea_varieties[-2:-2] = ["oolong"]
print(tea_varieties)

for tea in tea_varieties:
    print(tea, end="-")

if "oolong" in tea_varieties:
    print("\nyes, oolong is available")


# list-comprehension

squared_num = [x**2 for x in range(10)]
print(squared_num)

