import tkinter as tk
from PIL import Image, ImageTk

window = tk.Tk()
window.title("Hello World")
image = Image.open("RobloxScreenShot20260207_135959492.png")
image = ImageTk.PhotoImage(image)

image_label = tk.Label(window, image=image)
image_label.image = image
image_label.place(x=0, y=0, relwidth=1, relheight=1)
label = tk.Label(window, text="Good Morning", fg="white",bg="black")
label.pack()



def update_window():
   label.config(text="why did you click me?")

button = tk.Button(window, text="Click me", fg="yellow", bg="black", command=update_window)
button.pack(padx=15, pady=50)



window.mainloop()

fg = text colors
bg = backgound color
font = font style
padx, pady = spacing
row, column = grid placement
command = button action
.config() = update widget

import tkinter as tk

window = tk.Tk()
window.title("Testing")
window.geometry("500x500")
label = tk.Label(window, text="Guess: ")
label.pack()
entry = tk.Entry(window)
entry.pack()
button = tk.Button(window, text="click me")
button.pack()

window.mainloop()
