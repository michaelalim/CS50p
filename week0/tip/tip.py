def main():

    #take details
    meal_price = input("How much was the meal? ")
    tip_perc = input("What percentage would you like to tip? ")

    #convert both strings to needed variable -> float
    meal_price = convert_to_point_sys(meal_price)
    tip_perc = perc_to_dec(convert_to_point_sys(tip_perc))

    #print output with needed solving
    print(f"Leave ${(meal_price * tip_perc):.2f}")

#define converting function from string to int/float system
def convert_to_point_sys(percent):

    #strip the string to remove unnecessary spaces, remove "%" on suffix then return
    num = float(percent.strip().removesuffix("%").removeprefix("$"))

    return num

#define converting function from percentage to decimal
def perc_to_dec(percent):

    #convert to float, make it to decimal point system then return
    pointsys = float(percent) / 100

    return pointsys

main()
