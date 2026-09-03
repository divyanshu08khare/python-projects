def take_input():
    animal = input("What animal do you have?").strip().lower()
    age = int(input("What is its age?"))
    return animal, age

animal, age = take_input()

if (animal == "dog" and age<3):
    print("puppy-food")
elif (animal == "cat" and age>5):
    print("senior-cat-food")
else:
    print(f"we not deal in this {animal} category")
