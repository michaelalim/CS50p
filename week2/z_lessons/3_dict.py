students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Luna": "Ravenclaw",
    "Cedric": "Hufflepuff",
    "Draco": "Slytherin"
}

# student will only output keys, students[student] will output the value on each keys
# we use "student" as indices, instead of students[0] for 0th index, we use "hermione" as index"
for student in students:
    print(student, students[student], sep=", ")
