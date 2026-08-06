def factorial(n):
    # base case, end point
    if n == 1:
        return 1

    return n * factorial(n - 1)

result = factorial(int(input("Factoriak of: ")))

print(f"Answer: ",result)
