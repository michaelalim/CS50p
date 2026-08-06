# added a return with __str__ on the class with a print package on a loop

class Package:
    def __init__(self, id, sender, receiver, weight):
        self.id = id
        self.sender = sender
        self.receiver = receiver
        self.weight = weight

    def __str__(self):
        return f"Package {self.id}: {self.sender} to {self.receiver}, {self.weight}kg"

def main():
    packages = [
        Package(id=1, sender="Alice", receiver="Bob", weight=10),
        Package(id=2, sender="Bob", receiver="Charlie", weight=5)
    ]

    for package in packages:
        print(package)

if __name__ == "__main__":
    main()
