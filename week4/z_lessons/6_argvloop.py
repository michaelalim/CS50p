import sys

# another way to separate error handling
if len(sys.argv) < 2:
    sys.exit("Too few arguments.")

# sys.argv[1:] means it will start at index 1, not index 0. omitting after : means it will reach the end
for arg in sys.argv[1:]:
    print("Hello, my name is", arg)
