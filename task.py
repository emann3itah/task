from tkinter import *
from tkinter import messagebox

def c_to_f():
    try:
        c = float(myentry.get())
        f = (c * 9/5) + 32
        resultlabel.config(text=f"{f:.2f} °F")
    except:
        messagebox.showerror("Error", "Enter a number")

def f_to_c():
    try:
        f = float(myentry.get())
        c = (f - 32) * 5/9
        resultlabel.config(text=f"{c:.2f} °C")
    except:
        messagebox.showerror("Error", "Enter a number")

X= Tk()
X.title("Temperature Converter")
X.geometry("300x250")

myentry =Entry(X, font="Arial 14")
myentry.pack(pady=10)

mybutton=Button(X, text="C to F", width=20, command=c_to_f).pack(pady=5)
mybutton=Button(X, text="F to C", width=20, command=f_to_c).pack(pady=5)

resultlabel =Label(X, font="Arial 14 bold")
resultlabel.pack(pady=10)

X.mainloop()