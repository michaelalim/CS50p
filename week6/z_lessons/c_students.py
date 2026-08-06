students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        # shortcut to appending to dict new key name, getting the name
        student = {"name" : name, "house": house}
        students.append(student)

# key = lambda student (student being the key for this loop) student[name] getting the student name from the dictionary
for student in sorted(students, key = lambda student: student["name"]):
    print(f"{student['name']} is in {student['house']}.")

