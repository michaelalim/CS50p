def total(gall, sick, kn) -> int:
    return ((gall * 17 + sick) * 29 + kn)

coins = {"gall":100, "sick":50, "kn":25}

# while *coins is unpacking list and tuples, **coins unpacks dictionary
# instead of coins["gall"], coins["sick"], coins["kn"], we can do **coins
print(total(**coins), "knuts")

# *args
# **kwargs
