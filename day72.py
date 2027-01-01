points = {
    "O": 10,
    "A+": 9,
    "A": 8,
    "B+": 7,
    "B": 6,
    "U": 0
}

total = 0
subjects = int(input("Evlo subjects? "))

for i in range(subjects):
    grade = input(f"Subject {i+1} grade (O/A+/A/B+/B): ")
    total = total + points[grade]

cgpa = total / subjects
print("Un CGPA:", cgpa)
