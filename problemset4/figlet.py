import sys
import random
from pyfiglet import Figlet
figlet = Figlet()
list_fonts = figlet.getFonts()
if (len(sys.argv) == 3) and (sys.argv[1] == "-f" or sys.argv[1] == "-font"):
    if (sys.argv[2] in list_fonts):
        input1 = input(("Input: "))
        figlet.setFont(font=sys.argv[2])
        print(f"Output: {figlet.renderText(input1)}")
    else:
        sys.exit("Invalid usage")
elif len(sys.argv) == 1:
    input1 = input(("Input: "))
    random_font = random.choice(list_fonts)
    figlet.setFont(font=random_font)
    print(f"Output: {figlet.renderText(input1)}")
elif (len(sys.argv) == 2) or (sys.argv[1] != "-f" or sys.argv[1] != "-font"):
    sys.exit("Invalid usage")
else:
    sys.exit("Invalid usage")

