students = {}

for i in range(5):
    name = input(f"Enter name of student {i+1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks

topper = max(students, key=students.get)

average = sum(students.values()) / len(students)

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "D"

print("\n--- Student Details ---")
for name, marks in students.items():
    print(f"{name}: {marks} marks, Grade: {get_grade(marks)}")

print("\nTopper:", topper)
print("Average:", average)