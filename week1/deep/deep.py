def main():
    #ask user question
    answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").strip().title()

    #print yes if 42
    if (is_forty_two(answer) == True):
        print("Yes")
    else:
        print("No")

#define is forty two function, returning yes if it matches forty two
def is_forty_two(n):
    return n == "42" or n == "Forty-Two" or n == "Forty Two"

main()
