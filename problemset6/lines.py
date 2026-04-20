import sys
import os
if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
if len(sys.argv) == 1:
    sys.exit("Too few command-line arguments")

filename = sys.argv[1]

if not filename.endswith(".py"):
    sys.exit("Not a python file")
if not os.path.isfile(filename):
    sys.exit("File does not exist")

count = 0
with open(filename, 'r')as file:
        for line in file:
            line = line.strip()
            if line.startswith("#") or line == "":
                continue
            count += 1
print(count)
