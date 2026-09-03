def take_input():
    year = int(input("Enter the year\n"))
    return year

def leap_check(year):
    if((year%4==0 and year%100!=0) or (year%4==0 and year%100==0 and year%400==0)):
        return True
    else:
        return False

year = take_input()
output = leap_check(year)

if output:
    print(f"{year} is a leap year")
else: 
    print(f"{year} is not a leap year")