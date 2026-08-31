chai_types = {"Masala": "Spicy", "Ginger": "Zesty", "Green": "Mild"}
print(chai_types)

# throws key error
# print(chai_types["masaledar"]) 

print(chai_types.get("Masala"))
# does not throw any key error
print(chai_types.get("Masaledar"))

chai_types["Green"] = "Fresh"
print(chai_types)

for chai in chai_types:
    print(chai, chai_types[chai])


# this gives an error
# for key,values in chai_types:
#     print(key, values)


for key, values in chai_types.items():
    print(key, values)

print(chai_types.items())


if "Masala" in chai_types:
    print("Indeed")

if "Spicy" in chai_types.values():
    print("Indeed")

chai_types["Earl Grey"] = "Citrus"
print(chai_types)

print(chai_types.pop("Ginger"))
print(chai_types)

chai_types.popitem()
print(chai_types)


del chai_types["Masala"]
print(chai_types)

chai_types_2 = chai_types.copy()

print(chai_types_2 is chai_types)


squared_nums = {x:x**2 for x in range(6)}
print(squared_nums)

#for removing all data
squared_nums.clear()
print(squared_nums)


keys = ["delhi","bangalore","pune"]
default_value = 123

new_dictionary = dict.fromkeys(keys, default_value)
print(new_dictionary)