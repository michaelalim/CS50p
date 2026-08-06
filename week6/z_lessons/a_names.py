name = input("What's your name? ")

with open("names.txt", "a") as file:
    file.write(f"{name} \n")
    file.close()

# # what we know so far

# names = []

# for _ in range(3):
#     names.append(input("Name: "))

# for name in sorted(names):
#     print(f"Hello, {name}.")
