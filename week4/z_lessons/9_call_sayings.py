import sys
# you can use from lib if its on another folder as well
from lib import sayings

if len(sys.argv) == 2:
    sayings.hello(sys.argv[1])
