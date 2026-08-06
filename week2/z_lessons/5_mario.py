# faster coding for the area instead of nesting for i loop to for j loop

def main():
    print_area(3)

# structuring area
def print_area(area):
    # for n times (column)
    for _ in range(area):

        #get printing function
        print_row(area)

# making visuals
def print_row(area):
    #print function
    print("#" * area)

main()
