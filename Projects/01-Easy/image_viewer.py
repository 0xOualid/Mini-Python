### Image Viewer ###

from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("Simple Image Viewer")

# Open image
img = Image.open(r"C:\Users\OLID BK\Pictures\Screenshots\img\Cat.png")
img = img.resize((300, 300))

# Convert to Tkinter format
tk_img = ImageTk.PhotoImage(img)

label = Label(root, image=tk_img)
label.pack()

root.mainloop()

