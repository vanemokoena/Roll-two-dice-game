import random
from tkinter import Tk, Button, Label

DICE = ["\u2680", "\u2681", "\u2682", "\u2683", "\u2684", "\u2685"]


def roll():
    """Show two random dice faces."""
    label.configure(text=f"{random.choice(DICE)}{random.choice(DICE)}")


root = Tk()
root.geometry("700x500")
root.title("Let's roll some dice")

button = Button(root, text="Let's roll...", width=40, height=3,
                font=("Times", 14), bg="white", bd=2, command=roll)
button.pack(padx=10, pady=10)

label = Label(root, text="", font=("Times", 220))
label.pack()

root.mainloop()
