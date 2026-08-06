import sys

# this way, we will be able to catch all cases
if len(sys.argv) < 2:
    print("Too few arguments.")
elif len(sys.argv) > 2:
    print("Too many arguments.")
else:
    print("hello, my name is", sys.argv[1])

