#define main
def main():

    #get input from user how much the mass is
    mass = int(input("m: "))

    #call energycalc()
    energy = energycalc(mass)

    print(f"e: {energy:}")

#define energy calculator
def energycalc(m):

    #solve energy solution as per the activity
    e = m * 90000000000000000

    #return energy amount
    return e

#call main()
main()
