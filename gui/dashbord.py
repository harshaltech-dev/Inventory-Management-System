from db import conn,cursor
import tkinter as tk
from gui.product_page import open_product
from gui.supplier import open_supplier

# database to access the total count  
cursor.execute("SELECT COUNT(*) FROM products")
product_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM suppliers")
supplier_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM purchases")
purchases_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM sales")
sales_count = cursor.fetchone()[0]

# main window
root = tk.Tk()
root.title("Inventory Management System")
root.geometry("1000x600")
root.configure(bg="#f8f7f9")

# Heading
heading = tk.Label(
    root,
    text="Inventory Management System",
    font=("Arial", 24, "bold"),
    bg="#f1f5f9",
    fg="black"
)
heading.pack(pady=20)

# Sidebar
sidebar = tk.Frame(
    root,
    bg="#1e293b",
    width=200,
    height=500
)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Sidebar Buttons
menu_items = [
    ("Dashboard",None),
    ("Products",open_product),
    ("Suppliers",open_supplier),
    ("Purchases",None),
    ("sales",None),
    ("Sale Item",None),
    ("Stock History",None)
]


for item,function in menu_items:
    btn = tk.Button(
        sidebar,
        text=item,
        font=("Arial", 12),
        bg="#334155",
        fg="white",
        width=18,
        command= function

    )
    
    btn.pack(pady=10)

# Main Area
main_area = tk.Frame(
    root,
    bg="white"
)
main_area.pack(
    side="right",
    fill="both",
    expand=True
)

# Welcome Message
welcome = tk.Label(
    main_area,
    text="Welcome to Dashboard",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="black"
)
welcome.pack(pady=25)

# Cards Container
cards_frame = tk.Frame(
    main_area,
    bg="white"
)
cards_frame.pack(pady=10)

# Function to create Cards
def create_card(parent, title, count, color, text_color, row, column):

    card = tk.Frame(
        parent,
        bg=color,
        width=250,
        height=130
    )
    card.grid(row=row, column=column, padx=15, pady=15)
    card.pack_propagate(False)

    label = tk.Label(
        card,
        text=title,
        font=("Arial", 16, "bold"),
        bg=color,
        fg="black"
    )
    label.pack(pady=10)

    number = tk.Label(
        card,
        text=count,
        font=("Arial", 24, "bold"),
        bg=color,
        fg=text_color
    )
    number.pack()

# Four Dashboard Cards
create_card(
    cards_frame,
    "Total Products",
    product_count,
    "#DBEAFE",
    "#1D4ED8",
    0, 0
)

create_card(
    cards_frame,
    "Total Suppliers",
    supplier_count,
    "#DCFCE7",
    "#15803D",
    0, 1
)

create_card(
    cards_frame,
    "Total Purchases",
    purchases_count,
    "#FEF3C7",
    "#B45309",
    1, 0
)

create_card(
    cards_frame,
    "Total Sales",
    sales_count,
    "#F3E8FF",
    "#7E22CE",
    1, 1
)

root.mainloop()
