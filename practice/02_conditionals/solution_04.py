def take_color():
    color = input("tell your fruit color\n").strip().lower()
    return color

fruit_color_chart = {
   "green": "unripe",
   "yellow": "ripe",
   "brown": "overripe" 
}

def tell_fruit_status(input_color):
    if input_color in fruit_color_chart:
        print(f"your fruit is {fruit_color_chart[input_color]}")
    else:
        print("your fruit has some other issue")

fruit_color = take_color()
tell_fruit_status(fruit_color)