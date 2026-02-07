from tkinter import Label, Tk
import time

root = Tk()
root.title("2B Digital Clock")
root.geometry("450x190")
root.resizable(1,1)

text = ("system", 300)
background = "cyan"
foreground = "black"
width = 20


label = Label(root, font=text,bg = background,fg = foreground, bd=width)
label.grid(row=0,column=1)

def digital_clock():
    time_live = time.strftime("%I:%m:%S %p")
    label.config(text=time_live)
    label.after(200,digital_clock)

digital_clock()
root.mainloop()
