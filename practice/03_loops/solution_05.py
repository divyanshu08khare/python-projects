def take_input():
    myStr = input("enter the string\n").strip()
    return myStr

def find_non_repeating(str):
    for i in range(len(str)):
        flag = True
        for j in range( len(str)):
            if((j!=i) and (str[i] == str[j])):
                flag = False
                break
        if(flag):
            print(f"{str[i]} is the first non-repeating character")
            return

    print("no repeating character")
    return

str = take_input()
find_non_repeating(str)