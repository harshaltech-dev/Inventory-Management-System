import tkinter as tk
from tkinter import messagebox

def login():
    username = userName_input.get()
    password = password_input.get()

    if username == "" or password == "":
        messagebox.showwarning(
            "Warning",
            "Please enter username and password"
        )
    else:
        messagebox.showinfo(
            "success !",
            "login button working successfully !"
        )

    
root = tk.Tk()
root.title("inventroy managment")
root.geometry("900x600")
root.configure(bg="#75a6f1")

heading = tk.Label(
    root,
    text="inventory managment",
    font=("Arial",24,"bold"),
    fg="#020810"
)
heading.pack(pady=30)

login_frame = tk.Frame(
    root,
    bg="White",
    padx=40,
    pady=30
)
login_frame.pack(pady=40)

login_heading = tk.Label(
    login_frame,
    text="User Login",
    font=('Arial',20,"bold"),
    bg="white"
)
login_heading.pack(pady=15)

userName = tk.Label(
    login_frame,
    text="UserName",
    font=("Arial",20),
    bg="white"
)
userName.pack(anchor="w")

userName_input = tk.Entry(
    login_frame,
    font=("Arial",12),
    width=30

)
userName_input.pack(pady=10)

password_label = tk.Label(
    login_frame,
    text="Password",
    font=("Arial",20),
    bg="White"
)
password_label.pack(anchor="w")

password_input = tk.Entry(
    login_frame,
    font=("Arial",12),
    width=30,
    show="*"
)
password_input.pack(pady=10)

login_button = tk.Button(
    login_frame,
    text="Login",
    font=("Arial",12,"bold"),
    bg="#2563eb",
    fg="white",
    width=20,
    cursor="hand2",
    command=login
)
login_button.pack(pady=20),







root.mainloop()