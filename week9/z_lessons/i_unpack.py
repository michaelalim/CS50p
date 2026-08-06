def total(gall, sick, kn):
    return ((gall * 17 + sick) * 29 + kn)

coins = [100, 50, 25]

# *argument will unpack the list instead of using coins[0], coins[1], coins[2]
print(total(*coins), "knuts")

