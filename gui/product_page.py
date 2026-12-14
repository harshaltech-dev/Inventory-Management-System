from db import conn,cursor
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


def add_product_window():
    add_page = tk.Toplevel()
    add_page.title("Add Products")
    add_page.geometry("500x500")
    add_page.configure(bg="#f1f5f9")

    heading_add = tk.Label(
        add_page,
        text="Add New Product",
        font=("Arial",20,"bold"),
        bg="#f1f5f9"
    )
    heading_add.pack(pady=20)

    from_fram = tk.Frame(add_page,bg="#f1f5f9")
    from_fram.pack(pady=10)

    fields = [
        "product Name",
        "Category",
        "Purchase Price",
        "Selling Price",
        "Quantity",
        "Reorder Level"
    ]
    entris = {}
    def inset_data():
        query = """INSERT INTO products(product_name,category,
        purchase_price,selling_price,quantity,reorder_level)
        VALUE(%s,%s,%s,%s,%s,%s)"""

        values = (
            entris["product Name"].get(),
            entris["Category"].get(),
            entris["Purchase Price"].get(),
            entris["Selling Price"].get(),
            entris["Quantity"].get(),
            entris["Reorder Level"].get()
        )

        cursor.execute(query,values)
        messagebox.showinfo("success","product added successfull")
        add_page.destroy()
        conn.commit()


   
    for field in fields:
        label = tk.Label(
            from_fram,
            text=field,
            font=("Arial",12),
            bg="#f1f5f9"
        )
        label.pack(anchor="w", pady=5)

        entry = tk.Entry(
            from_fram,
            font=("Arial",12),
            width=30
        )
        entry.pack(pady=5)
        entris[field] = entry

    save_btn = tk.Button(
        add_page,
        text="save the product",
        font=("arial",12,"bold"),
        bg="#1D68D1",
        fg="white",
        width=15,
        command=inset_data

         )
    save_btn.pack(pady=20)
        

   
        

def open_product():

    page = tk.Toplevel()
    page.title("Product Management")
    page.geometry("800x500")
    page.configure(bg="#734ce8")

    # Heading
    heading = tk.Label(
        page,
        text="Product Management",
        font=("Arial", 20, "bold"),
        bg="#f1f5f9"
    )
    heading.pack(pady=20)

    # Add Product Button
    add_product = tk.Button(
        page,
        text="Add Product",
        font=("Arial", 12),
        width=13,
        bg="#1D68D1",
        fg="white",
        command=add_product_window
    )
    add_product.pack(anchor="e", padx=20, pady=10)

    # Cards Container
    cards_frame = tk.Frame(page, bg="#f1f5f9")
    cards_frame.pack(pady=20)

    # Total Products Card
    product_card = tk.Frame(
        cards_frame,
        bg="#DBEAFE",
        width=250,
        height=130
    )
    product_card.pack(side="left", padx=15)
    product_card.pack_propagate(False)

    product_label = tk.Label(
        product_card,
        text="Total Products",
        font=("Arial", 16, "bold"),
        bg="#DBEAFE"
    )
    product_label.pack(pady=15)

    cursor.execute("SELECT COUNT(*) FROM products")
    total_count = cursor.fetchone()[0]

    query = """SELECT quantity FROM products"""
    cursor.execute(query,)
    total_stock = cursor.fetchall()
    low_stock = 0
    for i in total_stock:
        quantity = i[0]
        if quantity <= 5:
            low_stock += 1

    product_count = tk.Label(
        product_card,
        text=total_count,
        font=("Arial", 25, "bold"),
        fg="#1D4ED8",
        bg="#DBEAFE"
    )
    product_count.pack()

    # Low Stock Card
    stock_card = tk.Frame(
        cards_frame,
        bg="#DCFCE7",
        width=250,
        height=130
    )
    stock_card.pack(side="left", padx=15)
    stock_card.pack_propagate(False)

    stock_label = tk.Label(
        stock_card,
        text="Low Stock",
        font=("Arial", 16, "bold"),
        bg="#DCFCE7"
    )
    stock_label.pack(pady=15)

    stock_count = tk.Label(
        stock_card,
        text=low_stock,
        font=("Arial", 25, "bold"),
        fg="#15803D",
        bg="#DCFCE7"
    )
    stock_count.pack()
    def load_products():
        product_table.delete(*product_table.get_children())
    
        query = """SELECT * FROM products"""
    
        cursor.execute(query)
        result = cursor.fetchall()
    
        for i in result:
            product_table.insert("", "end", values=i)

    def searchpro():
            pro_name = search_entry.get()

            if pro_name == "":
                load_products()
                return

            query = """SELECT * FROM products
            WHERE product_name = %s"""
            cursor.execute(query,(pro_name,))
            result = cursor.fetchone()
            product_table.delete(*product_table.get_children())
            product_table.insert("","end",values=result)


    # Search Frame
    
    search_frame = tk.Frame(page, bg="#f1f5f9")
    search_frame.pack(fill="x", padx=20, pady=10)

    # Search Label
    search_label = tk.Label(
        search_frame,
        text="Search Product:",
        font=("Arial", 12, "bold"),
        bg="#f1f5f9"
    )
    search_label.pack(side="left", padx=5)
    
    # Search Entry
    search_entry = tk.Entry(
        search_frame,
        font=("Arial", 12),
        width=30
        
    )
    search_entry.pack(side="left", padx=10)

    # Search Button
    search_btn = tk.Button(
        search_frame,
        text="Search",
        font=("Arial", 11),
        bg="#1D68D1",
        fg="white",
        width=10,
        command=searchpro
    )
    search_btn.pack(side="left", padx=5)
    show_btn = tk.Button(
    search_frame,
    text="Show All",
    font=("arial",11),
    bg="#1D68D1",
    fg="white",
    width=10,
    command=load_products
    )
    show_btn.pack(side="left", padx=5)


    
    # Products Table Frame
    table_frame = tk.Frame(page, bg="white")
    table_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Table Columns
    columns = (
        "ID",
        "Product Name",
        "Category",
        "Purchase Price",
        "Selling Price",
        "Quantity"
    )

    # Create Table
    product_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    # Column Headings
    for col in columns:
        product_table.heading(col, text=col)

    # Column Width
    product_table.column("ID", width=50, anchor="center")
    product_table.column("Product Name", width=150)
    product_table.column("Category", width=100)
    product_table.column("Purchase Price", width=100)
    product_table.column("Selling Price", width=100)
    product_table.column("Quantity", width=80)

    # Add Sample Data
    query = """SELECT * FROM products"""
    cursor.execute(query)
    result = cursor.fetchall()
    for i in result:
        product_table.insert("","end",values=(i))

   



    

    product_table.pack(fill="both", expand=True)
    


