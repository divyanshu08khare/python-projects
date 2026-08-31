mySet = {1,2,2,2,4,5,6,5,7}
mySet1 = set()

print(mySet)
print(12 in mySet)
# print(mySet[0])
print(mySet1)

mySet1.add("orange")
print(mySet1)
mySet1.update({"yellow", "red"})
print(mySet1)




# remove()   → error if missing
# discard()  → no error if missing

mySet1.discard("yellowish")
print(mySet1)


# a | b , a.union(b) (union)
# a & b , a.intersection(b) (intersection)
# a - b
# a ^ b , In one but not both


# Set cannot hold mutable objects that are lists or dictionary