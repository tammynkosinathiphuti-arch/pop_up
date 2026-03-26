import tkinter as tk
from tkinter import Tk, Button, BOTTOM
from tkinter import messagebox
from tkinter import simpledialog

#create tkinter window
root = Tk()

#root window title and dimensions
root.title("Greetings")
root.geometry("500x300")

def onClick():
    name = simpledialog.askstring("name", "please enter your name:")
    message = f"Hello, {name}! Welcome!"
    messagebox.showinfo("Greetings", message)


button = Button(root, text ="Click me", command=onClick, height=5, width=12)

button.pack(side = BOTTOM)

root.mainloop()

