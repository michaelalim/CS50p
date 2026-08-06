#Ask name
#Remove unnecessary whitespaces on name (e.g. "    Michael    ") and Capitalizes name
#title() instead of capitalize() will make it capitalize even with multiple strings, fname and lname
name = input("What's your full name? ").strip().title()

#print out hello to name given
print(f"Hello, {name}")
