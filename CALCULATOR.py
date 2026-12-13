import tkinter as tk

DARK = "#333333"
GREY="#666666"
ORANGE="#ff9f0a"

def add_digit(text):
    entry.insert(tk.END, text)

def clear():
    entry.delete(0,tk.END)

def backspace():
    entry.delete(len(entry.get())-1,tk.END)

def make_button(text, row, col, color, command, span=1):
    tk.Button(window, text=text, font=("Arial", 16), bg=color, fg="white",
              bd=0, width=5, height=2, command=command
              ).grid(row=row, column=col, columnspan=span,
                     sticky="nsew", padx=2, pady=2)

def calculate():
    expression=entry.get()
    allowed="0123456789+-/*."
    for ch in allowed:
        if ch not in allowed: 
            show("ERROR")
            return

    try:
        result=eval(expression)
    except ZeroDivisionError:
        result = "Cannot divide by 0"
    except Exception:
        result = "Error"
    if isinstance(result, float) and result.is_integer():
        result = int(result)
    show(result)
    

def show(value):
    entry.delete(0,tk.END)
    entry.insert(0,str(value))


window = tk.Tk()
window.title("Calculator")
window.configure(bg="black")

entry = tk.Entry(window, font=("Arial", 28), justify="right",
                 bg="black", fg="white", bd=0, insertbackground="black")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="ew")

make_button("AC",1,0,GREY,clear,span=2)
make_button("\u232b",1,2,GREY,backspace)
make_button("\u00f7",1,3,ORANGE,lambda: add_digit("/"))

make_button("7", 2, 0, DARK, lambda: add_digit("7"))
make_button("8", 2, 1, DARK, lambda: add_digit("8"))
make_button("9", 2, 2, DARK, lambda: add_digit("9"))
make_button("x", 2, 3, ORANGE, lambda: add_digit("*"))

make_button("4", 3, 0, DARK, lambda: add_digit("4"))
make_button("5", 3, 1, DARK, lambda: add_digit("5"))
make_button("6", 3, 2, DARK, lambda: add_digit("6"))
make_button("-", 3, 3, ORANGE, lambda: add_digit("-"))

make_button("1", 4, 0, DARK, lambda: add_digit("1"))
make_button("2", 4, 1, DARK, lambda: add_digit("2"))
make_button("3", 4, 2, DARK, lambda: add_digit("3"))
make_button("+", 4, 3, ORANGE, lambda: add_digit("+"))

make_button("0", 5, 0, DARK, lambda: add_digit("0"), span=2)
make_button(".", 5, 2, DARK, lambda: add_digit("."))
make_button("=",5,3,ORANGE,calculate)

window.mainloop()