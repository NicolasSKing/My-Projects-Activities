import random
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk


COLORS = ["RED", "YELLOW", "GREEN", "BLUE", "PURPLE", "BLACK"]
TRIES = 10
CODE_LENGTH = 4

def generate_code():
    code = []

    for _ in range(CODE_LENGTH):
        color = random.choice(COLORS)
        code.append(color)
    return code

def guess_code():
    guess = entry.get().upper().split(" ")

    if len(guess) != CODE_LENGTH:
         messagebox.showerror("Error", f"You must guess {CODE_LENGTH} colors.")
         return None

    for color in guess:
            if color not in COLORS:
                messagebox.showerror("Error", f"Invalid color: {color}. try again.")
                return None

    return guess

def check_code(guess, real_code):
    color_counts = {}
    correct_pos = 0
    incorrect_pos = 0

    for color in real_code:
        if color not in color_counts:
            color_counts[color] = 0
        color_counts[color] += 1

    for guess_color, real_color in zip(guess, real_code):
        if guess_color == real_color:
            correct_pos += 1
            color_counts[guess_color] -= 1

    for guess_color, real_color in zip(guess, real_code):
        if (
            guess_color in color_counts
            and color_counts[guess_color] > 0
            and guess_color != real_color
        ):
            incorrect_pos += 1
            color_counts[guess_color] -= 1

    return correct_pos, incorrect_pos

root = tk.Tk()
root.title("Mastermind")
root.geometry("1000x600")
root.resizable(False, False)

bg_image = Image.open("backgroun tkinter game.jpg")
bg_image = bg_image.resize((1000, 600))
bg_image = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

code = generate_code()
attempt = 0

title_label = tk.Label(
    root,
    text="Mastermind Game",
    font=("Comic Sans Ms", 20, "bold"),
    fg="black",
    bg="purple"
)
title_label.pack(pady=10)

instruction_label = tk.Label(
    root,
    text="Enter 4 colors separated by space (example: RED BLUE GREEN YELLOW)",
    font=("Arial", 15, "bold"),
    fg="black",
    bg="purple"
)
instruction_label.pack()

colors_label = tk.Label(
    root,
    text="Valid colors: " + ", ".join(COLORS),
    font=("Arial", 15, "bold"),
    fg="black",
    bg="purple"
)
colors_label.pack(pady=5, padx=5)

entry = tk.Entry(
    root,
    width=50,
    font=("Arial", 12),
    bg="#f0f0f0",
    fg="#000000",
    bd=3,
    relief="sunken",
)
entry.pack(pady=10, padx=10)

result_label = tk.Label(root, text="", font=("Arial", 15, "bold"), bg="green", fg="black")
result_label.pack(pady=10,padx=10)

attempt_label = tk.Label(root, text=f"Attempts left: {TRIES}", font=("Arial", 15), bg="green", fg="black")
attempt_label.pack()

def submit_guess():
    global attempt
    guess = guess_code()

    if guess is None:
        return

    attempt += 1

    correct_pos, incorrect_pos = check_code(guess, code)
    result_label.config(
        text=f"Correct Position: {correct_pos} | Wrong Position: {incorrect_pos}"
    )

    attempt_label.config(text=f"Attempts Left: {TRIES - attempt}")

    entry.delete(0, tk.END)

    if correct_pos == CODE_LENGTH:
        messagebox.showinfo("Winner!", f"You guessed the code in {attempt} tries!.")
        root.destroy()

    elif attempt == TRIES:
        messagebox.showinfo("Game Over", f"You ran out of tries!\nCode was: {' '.join(code)}")
        root.destroy()

submit_button = tk.Button(
    root,
    text="Submit Guess",
    command=submit_guess,
    bg="#4CAF50",
    fg="white",
    font=("Comic Sans Ms", 14, "bold"),
    activebackground="#45a049",
    relief="raised",
    bd=5,
)
submit_button.pack(pady=10)

root.mainloop()







