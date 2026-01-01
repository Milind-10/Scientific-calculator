import tkinter as tk

from calculator_logic import evaluate_expression

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x600")
root.configure(bg="#2E2E2E")


expression_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=expression_var,
    font = ("Arial", 24),
    bd=10,
    insertwidth=2,
    width=20,
    justify="right",
    bg="#F0F0F0",
    fg="#000000"
)

display.pack(padx=10, pady=(20,10), fill="x")

#Button Click handlers

def on_button_click(char):
    current_expression = expression_var.get()
    expression_var.set(current_expression + str(char))

def on_clear():
    expression_var.set("")

def on_equals():
    current_expression = expression_var.get()

#Send expression to backend
    result = evaluate_expression(current_expression)

#Display Result
    expression_var.set(result)


#Button Layout    
button_frame = tk.Frame(root, bg="#2E2C2C")
button_frame.pack(fill="both",expand=True, padx=5, pady=5)

#Define button layout in grid

buttons = [
    ('sin',0,0), ("cos",0,1), ("tan",0,2), ("log",0,3),
    ('(',1,0), (")",1,1), ("sqrt",1,2), ("^",1,3),
    ("7",2,0), ("8",2,1), ("9",2,2), ("/",2,3),
    ("4",3,0,), ("5",3,1), ("6",3,2), ("*",3,3),
    ("1",4,0), ("2",4,1), ("3",4,2), ("-",4,3),
    ("0",5,0), (".",5,1), ("pi",5,2), ("+",5,3),
    ("C",6,0,2), ("=", 6,2,2)
]



# Configure grid weights so buttons expand to fill space

for i in range(7):
    button_frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    button_frame.grid_columnconfigure(i, weight=1)


# Create and place all the buttons
for(text,Row,col,*span) in buttons:

    column_span = span[0] if span else 1

# Use 'lambda' to pass the button's text to the click function

    if text== "C":
        action = on_clear
    elif text== "=":
        action = on_equals
    elif text == "sin":
        action = lambda t='sin(': on_button_click(t)
    elif text == "cos":
        action = lambda t='cos(': on_button_click(t)
    elif text == "tan":
        action = lambda t='tan(': on_button_click(t)
    elif text == "log":
        action = lambda t='log10(': on_button_click(t)
    elif text == "sqrt":
        action = lambda t='sqrt(': on_button_click(t)
    elif text == "pow":
        action = lambda t='**(': on_button_click(t)
    elif text == "pi":
        action = lambda t='pi': on_button_click(t)
    else:
        action= lambda t=text: on_button_click(t)


    btn = tk.Button(
        button_frame,
        text = text,
        font =('Arial',16, 'bold'),
        command=action,
        bg="#4A4A4A",
        fg="#FFFFFF",
        activebackground="#555555",
        activeforeground="#FFFFFF",
        relief="raised",
        bd=4
        )

    btn.grid(row=Row, column=col, columnspan=column_span, sticky="nsew", padx=2,pady=2)



#Start application
root.mainloop()