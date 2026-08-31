def take_input():
    marks = float(input("Enter your marks\n"))
    return marks

def assign_grade(marks):
    grade = None

    if marks>100 or marks<0:
        print("Enter valid marks")
        exit()


    if marks>89:
        grade = 'A'
    elif marks>79:
        grade = 'B'
    elif marks>69:
        grade = 'C'
    elif marks>59:
        grade = 'D'
    else:
        grade = 'F'

    return grade

marks = take_input()
grade = assign_grade(marks)
print(f"your grade is {grade}")