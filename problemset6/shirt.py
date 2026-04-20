import os
from PIL import Image, ImageOps
import sys

if len(sys.argv) != 3:
    sys.exit("Invalid command-line arguments")

input_file = sys.argv[1]
output_file = sys.argv[2]

if not input_file.endswith((".jpg", ".jpeg", ".png")) or not output_file.endswith((".jpg", ".jpeg", ".png")):
    sys.exit("Invalid input")
if input_file[-4:] != output_file[-4:]:
    sys.exit("Input and output have different extensions")



try:
    with Image.open(input_file) as input_img, Image.open("shirt.png") as shirt:
        resized_input = ImageOps.fit(input_img, shirt.size)
        resized_input.paste(shirt, (0, 0), shirt)
        resized_input.save(output_file)


except FileNotFoundError:
    sys.exit("Input does not exist")
