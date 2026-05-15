name=input("Enter student name: ")
physics=int(input("Enter physics marks: "))
chemistry=int(input("Enter chemistry marks: "))
maths=int(input("Enter maths marks: "))

def gradegiver(maths, physics, chemistry):
    grade = (maths + physics + chemistry) / 3
    if grade >= 90:
        return 'A'
    elif grade >= 80:
        return 'B'
    elif grade >= 70:
        return 'C'
    elif grade >= 60:
        return 'D'
    else:
        return 'F'
print("Student Name: ", name)
print("Grade: ", gradegiver(maths, physics, chemistry))