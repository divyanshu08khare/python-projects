

def classify(age):
    if(age<18):
        return "children"
    else:
        return "adult"

def take_input():
    user_pool = {
    "children": 0,
    "adult": 0
    }
    total_number = int(input("How many tickets would you like to buy?\n"))
    

    for iterator in range(1,total_number+1):
        age = int(input(f"enter customer {iterator} age:\n"))
        category = classify(age)
        user_pool[category] += 1

    day = input("Enter the day for which you want the ticket for\n").lower()
    return day, user_pool

def calculate_ticket_price(day, user_pool):
    total_price = 0
    for category in user_pool:
        if category == "children":
            total_price += 8*user_pool[category]
        else:
            total_price += 12*user_pool[category]


    if day=="wednesday":
        total_user_count = sum(user_pool.values())
        
        discount_price = 2*total_user_count
        total_price -= discount_price

    return total_price

ticket_day, user_pool = take_input()
total_cost = calculate_ticket_price(ticket_day, user_pool)
print(f"your total ticket cost is ${total_cost}")
