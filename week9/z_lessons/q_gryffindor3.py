# list comprehensions

students = ["Hermione", "Harry", "Ron"]

# do one dictionary for student in students
gryffindor = [{"name": student, "house": "Gryffindor"} for student in students]

print(gryffindor)
