import sys
from tabulate import tabulate
import os
import csv
if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
if len(sys.argv) == 1:
    sys.exit("Too few command-line arguments")

filename = sys.argv[1]

if not filename.endswith(".csv"):
    sys.exit("Not a CSV file")
try:
    with open(filename, newline='') as file:
        reader = csv.reader(file)
        header = next(reader)
        rows = [row for row in reader]
except FileNotFoundError:
        sys.exit("File does not exist")

print(tabulate(rows, headers=header, tablefmt="grid"))
