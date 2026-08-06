results = ["Mario", "Luigi"]

# add characters inidividually
results.append("Peach")
results.append("Toad")

# error, will result to printed brackets
results.append(["Bowser", "Donkey Kong"])

results.remove(["Bowser", "Donkey Kong"])

results.extend(["Bowser", "Donkey Kong"])

print(results)
