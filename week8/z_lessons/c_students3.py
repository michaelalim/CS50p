# __init__ == initialize
# __str__ == print wants to see string


class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise ValueError("Missing Name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid House")
        if not patronus:
            raise ValueError("Missing Patronus Spell")
        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house}"

    def charm(self):
        match self.patronus:
            case "Stag":
                return "🐎"
            case "Otter":
                return "🦦"
            case "Jack Russell Terrier":
                return "🐕"
            case _:
                return "🪄"


def main():
    student = get_student()
    # print(f"{student.name} from {student.house}") # prints Name from House
    print("Expecto Patronum!")  # prints <__main__.Student object at 0x7588ffdeaf90>
    print(student.charm())  # prints charm


def get_student():
    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ")
    return Student(name, house, patronus)


if __name__ == "__main__":
    main()
