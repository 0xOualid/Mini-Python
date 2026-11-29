### ASCII Art ###

import termcolor
import pyfiglet

name = input("Enter the name you want to use: ")
color = input("Enter the color you want to use: ")

ascii_art = termcolor.colored(pyfiglet.figlet_format(name), color=color)

print(ascii_art)

