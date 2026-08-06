students = [
    {
        "name" : "Hermione",
        "house" : "Gryffindor",
        "patronus" : "Otter"
    },
    {
        "name" : "Harry",
        "house" : "Gryffindor",
        "patronus" : "Stag"
    },
    {
        "name" : "Ron",
        "house" : "Gryffindor",
        "patronus" : "Jack Russell Terrier"
    },
    {
        "name" : "Draco",
        "house" : "Slytherin",
        "patronus" : None
    }
]

for student in students:
    print(f"{student["name"]} of {student["house"]}. Their patronus being {student["patronus"]}.")
