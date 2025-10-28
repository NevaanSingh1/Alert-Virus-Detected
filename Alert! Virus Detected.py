from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Virus Detected", "Alert! A virus has been detected on your system.")

button = Button(root, text="Scan for Virises", command = msg)
button.place(x=40, y=80)
root.mainloop()
