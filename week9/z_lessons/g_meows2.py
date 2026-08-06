import sys

if len(sys.argv) == 1:
    print("meow")
elif len(sys.argv) == 3 and sys.argv[1] == "-n":
    num = int(sys.argv[2])
    for _ in range(num):
        print("meow")
else:
    print("usage: meows.py")
