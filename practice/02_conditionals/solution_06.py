def take_input():
    distance = float(input("How much distance you wish to travel?\n"))
    return distance

def mode_of_transport(distance):
    if(distance<3):
        print(f"you can walk to your destination")
    elif(distance>=3 and distance<=15):
        print("you can take a bike to your destination")
    else:
        print("take your car")

distance = take_input()
mode_of_transport(distance)