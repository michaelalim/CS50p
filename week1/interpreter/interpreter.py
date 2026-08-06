def main():
    # get arithmetic solution from user
    solve = input("Expression: ").strip()

    # do a breakdown of what is written using breakdown() function
    n1, sym, n2 = breakdown(solve)

    print(solve_problem(n1, sym, n2))


# define breakdown float, arithmetic symbol, float
def breakdown(solution):
    # split the string into three parts, num, symbol, num
    num1, symbol, num2 = solution.split(" ")

    return num1, symbol, num2

# define solving the problem using solve()
def solve_problem(x, sym, y):

    # convert nums from strings to floats
    x = float(x)
    y = float(y)

    # error handler
    if not (sym == "+" or sym == "-" or sym == "*" or sym == "/" or sym == "%"):
        print("Please use +, -, *, /, or %(modulo)")
        return

    # solution
    if sym == "+":
        return x + y
    elif sym == "-":
        return x - y
    elif sym == "*":
        return x * y
    elif sym == "/":
        return x / y
    else:
        return x % y

main()
