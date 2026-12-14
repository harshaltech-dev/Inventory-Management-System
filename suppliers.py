from db import conn, cursor


def add_supplier():
    supplier_name = input("Enter supplier name: ")
    conact_person = input("Enter contact person: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    query = """INSERT INTO suppliers
    (supplier_name, conact_person, phone, email, address)
    VALUES (%s, %s, %s, %s, %s)"""

    values = (supplier_name, conact_person, phone, email, address)

    cursor.execute(query, values)
    conn.commit()

    print("Supplier added successfully!")


def view_suppliers():
    query = "SELECT * FROM suppliers"

    cursor.execute(query)
    result = cursor.fetchall()

    if result:
        for i in result:
            print(i)
    else:
        print("No suppliers found!")

def search_supplier():
    supplier_id = int(input("Enter supplier ID: "))

    query = """SELECT * FROM suppliers
    WHERE supplier_id = %s"""

    values = (supplier_id,)

    cursor.execute(query, values)
    result = cursor.fetchone()

    if result:
        print("Supplier Details:")
        print(result)
    else:
        print("Supplier not found!")


def update_supplier():
    supplier_id = int(input("Enter supplier ID: "))

    query = """SELECT supplier_id FROM suppliers
    WHERE supplier_id = %s"""

    cursor.execute(query, (supplier_id,))
    result = cursor.fetchone()

    if result is None:
        print("Supplier not found!")
        return

    supplier_name = input("Enter new supplier name: ")
    conact_person = input("Enter new contact person: ")
    phone = input("Enter new phone: ")
    email = input("Enter new email: ")
    address = input("Enter new address: ")

    query = """UPDATE suppliers
    SET supplier_name = %s,
        conact_person = %s,
        phone = %s,
        email = %s,
        address = %s
    WHERE supplier_id = %s"""

    values = (supplier_name, conact_person, phone,
              email, address, supplier_id)

    cursor.execute(query, values)
    conn.commit()

    print("Supplier updated successfully!")

def delete_supplier():
    supplier_id = int(input("Enter supplier ID: "))

    query = """SELECT supplier_id FROM suppliers
    WHERE supplier_id = %s"""

    cursor.execute(query, (supplier_id,))
    result = cursor.fetchone()

    if result is None:
        print("Supplier not found!")
        return

    query = """DELETE FROM suppliers
    WHERE supplier_id = %s"""

    cursor.execute(query, (supplier_id,))
    conn.commit()

    print("Supplier deleted successfully!")



while True:
    print("===== SUPPLIER MANAGEMENT =====")
    print("1. Add Supplier")
    print("2. View Suppliers")
    print("3. Search Supplier")
    print("4. Update Supplier")
    print("5. Delete Supplier")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_supplier()

    elif choice == "2":
        view_suppliers()

    elif choice == "3":
        search_supplier()

    elif choice == "4":
        update_supplier()

    elif choice == "5":
        delete_supplier()

    elif choice == "6":
        break

    else:
        print("Invalid choice")

