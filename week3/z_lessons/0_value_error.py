# this is not well as we dont need to print right away after assigning x; proceed to 1_value_error2.py

try:
    x = int(input("What's x? "))
    print(f"x is {x}.")

except ValueError:
    print("x is not an integer.")
