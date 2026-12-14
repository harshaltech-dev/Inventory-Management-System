import tkinter as tk
from tkinter import ttk
def open_supplier():
    supplier = tk.Toplevel()
    supplier.title("Supplier page")
    supplier.geometry("600x900")
    supplier.configure(bg="#f1f5f9")

    heading = tk.Label(
        supplier,
        text="supplier page",
        font=("Arial",20,"bold"),
        fg="#020a13"

    )
    heading.pack(pady=20)

    add_supplier = tk.Button(
        supplier,
        text="add Supplier",
        font=("Arial", 12),
        width=13,
        bg="#1D68D1",
        fg="white",

    )
    add_supplier.pack(anchor="e" ,padx=20,pady=10)


    # Cards Container
    frame = tk.Frame(supplier, bg="#F8FAFC")
    frame.pack(pady=20)

    # Total Suppliers Card
    total_supplier = tk.Frame(
        frame,
        bg="#DBEAFE",
        width=250,
        height=140
    )
    total_supplier.pack(side="left", padx=15)
    total_supplier.pack_propagate(False)

    total_label = tk.Label(
        total_supplier,
        text="Total Suppliers",
        font=("Arial", 16, "bold"),
        fg="#1E40AF",
        bg="#DBEAFE"
    )
    total_label.pack(pady=(20, 10))

    total_count_label = tk.Label(
        total_supplier,
        text="22",
        font=("Arial", 28, "bold"),
        fg="#2563EB",
        bg="#DBEAFE"
    )
    total_count_label.pack()

    # Active Suppliers Card
    active_supplier = tk.Frame(
        frame,
        bg="#EDE9FE",
        width=250,
        height=140
    )
    active_supplier.pack(side="left", padx=15)
    active_supplier.pack_propagate(False)

    active_label = tk.Label(
        active_supplier,
        text="Active Suppliers",
        font=("Arial", 16, "bold"),
        fg="#5B21B6",
        bg="#EDE9FE"
    )
    active_label.pack(pady=(20, 10))

    active_total = tk.Label(
        active_supplier,
        text="12",
        font=("Arial", 28, "bold"),
        fg="#7C3AED",
        bg="#EDE9FE"
    )
    active_total.pack()

        #search frame 
    search_frame = tk.Frame(
        supplier,
        bg="#f1f5f9"
    )
    search_frame.pack(fill="x", padx=20,pady=10)

    # search label
    search_label = tk.Label(
        search_frame,
        text="Search",
        font=("Arial",12,"bold"),
        bg="#f1f5f9"

    )
    search_label.pack(side="left",padx=5)

    search_entry = tk.Entry(
        search_frame,
        font=("Arial",12),
        width=30
    )
    search_entry.pack(side="left",padx=5)

    search_button = tk.Button(
        search_frame,
        text="Serach",
        font=("Arial",12),
        bg="#8276e7",
        fg="white",
        width=10
    )
    search_button.pack(side="left",padx=5)

    show_table = tk.Button(
        search_frame,
        text="show",
        font=("Arial",12),
        bg="#54c7e1",
        fg="white",
        width=10
    )
    show_table.pack(side="left",padx=5)



    # Table Frame
    table_frame = tk.Frame(
        supplier,
        bg="#F8FAFC"
    )
    table_frame.pack(fill="both", expand=True, padx=20, pady=20)



    # Table Columns
    columns = (
        "Supplier ID",
        "Supplier Name",
        "Contact Person",
        "Phone",
        "Email",
        "Address"
    )

    # Create Table
    supplier_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    # Column Headings
    for col in columns:
        supplier_table.heading(col, text=col)

    # Column Width
    supplier_table.column("Supplier ID", width=80, anchor="center")
    supplier_table.column("Supplier Name", width=150, anchor="center")
    supplier_table.column("Contact Person", width=130,anchor="center")
    supplier_table.column("Phone", width=120,anchor="center")
    supplier_table.column("Email", width=180,anchor="center")
    supplier_table.column("Address", width=150,anchor="center")

    # Sample Data
    supplier_table.insert(
        "",
        "end",
        values=(1, "Raj Traders", "Raj Patil",
            "9876543210", "raj@gmail.com", "Shirpur")
    )

    # Display Table
    supplier_table.pack(fill="both", expand=True)
