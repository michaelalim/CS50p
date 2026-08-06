import sys

try:
    print("hello, my name is", sys.argv[1])
except IndexError:
    # entered python 3_argv.py and not python 3_argv.py Michael
    print("Too few arguments.")
