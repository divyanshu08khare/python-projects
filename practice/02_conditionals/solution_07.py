def take_order():
    print("Good day, what would you like to have?")
    coffe_size = input("What size of coffee would you like to have?\n")
    espresso_shot = input("would you like an extra espresso shot?\n").lower()

    return coffe_size, espresso_shot

def prepare_order(size, espresso):
    if espresso == "yes":
        order = f"here is your {size} coffee with espresso shot"
    else:
        order = f"here is your {size} coffee"

    return order

size, espresso = take_order()
order = prepare_order(size, espresso)
print(order)