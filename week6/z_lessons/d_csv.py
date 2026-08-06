import csv

students = []

with open("students.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        # dict reader enables a header file on the csv, and choose the appropriate column for printing/outputting
        students.append({"name": row["name"], "house": row["house"]})

# key = lambda student (student being the key for this loop) student[name] getting the student name from the dictionary
for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is in {student['house']}.")
