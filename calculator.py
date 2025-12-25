from tkinter import *

class MyClass:
    def __init__(self, display):
        self.display = display
        self.data = ""

    def add(self):
        self.data += "+"
        self.display.set(self.data)

    def sub(self):
        self.data += "-"
        self.display.set(self.data)

    def mul(self):
        self.data += "*"
        self.display.set(self.data)

    def div(self):
        self.data += "/"
        self.display.set(self.data)

    def num(self, button):
        self.data += str(button)
        self.display.set(self.data)

    def equal(self):
        try:
            self.data = str(eval(self.data))
            self.display.set(self.data)
        except:
            self.display.set("Syntax Error")
            self.data = ""

    def clr(self):
        self.data = ""
        self.display.set("")

    def backspace(self):
        if self.data:
            self.data = self.data[:-1]
            self.display.set(self.data)
        else:
            self.display.set("")

window = Tk()
window.title("Calculator")
window.geometry("300x350")
window.configure(background="#1e1e1e")
display_var = StringVar()
display_var.set("")

label = Label(
    window,
    textvariable=display_var,
    font=("Consolas", 28, "bold"),
    bg="#1e1e1e",
    fg="white",
    borderwidth=0,
    anchor="e",  # right align text
    padx=10,
    height=2,
    width= 13,
    relief="sunken"
)
label.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

calc = MyClass(display_var)

Button(window, text="+",width=3, height=3,bg="#343434",fg="white", command=calc.add).grid(row=1, column=3)
Button(window, text="-",width=3, height=3,bg="#343434",fg="white", command=calc.sub).grid(row=2, column=3)
Button(window, text="*",width=3, height=3,bg="#343434",fg="white", command=calc.mul).grid(row=3, column=3)
Button(window, text="/",width=3, height=3,bg="#343434",fg="white", command=calc.div).grid(row=4, column=3)

Button(window, text="1",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(1)).grid(row=1, column=0)
Button(window, text="2",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(2)).grid(row=1, column=1)
Button(window, text="3",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(3)).grid(row=1, column=2)
Button(window, text="4",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(4)).grid(row=2, column=0)
Button(window, text="5",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(5)).grid(row=2, column=1)
Button(window, text="6",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(6)).grid(row=2, column=2)
Button(window, text="7",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(7)).grid(row=3, column=0)
Button(window, text="8",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(8)).grid(row=3, column=1)
Button(window, text="9",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(9)).grid(row=3, column=2)
Button(window, text="0",width=8, height=3,bg="#343434",fg="white", command=lambda: calc.num(0)).grid(row=4, column=1)
Button(window, text="=",width=8, height=3,bg="#343434",fg="white", command=calc.equal).grid(row=4, column=2)
Button(window, text="C",width=8, height=3,bg="#343434",fg="white", command=calc.clr).grid(row=4, column=0)
Button(window, text="<-",width=2, height=1,bg="#343434",fg="white", command=calc.backspace).grid(row=0, column=0)


window.mainloop()
