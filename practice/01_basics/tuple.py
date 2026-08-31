# tuple is immutable

tea_types = ("Black", "Green", "Oolong")

more_teas = ("Herbal", "White")

all_teas = tea_types + more_teas
print(all_teas)


tea1 = ["green", "black"]
tea2 = ["oolong"]
tea_total = tea1 + tea2
print(tea_total)


# slicing, conditionals work same

print(tea1.count("black"))



# unpacking
(tea_one, tea_two, tea_three) = tea_types
print(tea_one)

[list1, list2] = tea1
print(list1)