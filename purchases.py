from db import conn,cursor

def add_purchases():
    supplier_id = int(input("enter the id: "))
    total_amount = float(input("enter total amount: "))
    status = input("enter the status: ")

    query = """INSERT INTO purchases(supplier_id,total_amount,status)
    VALUES(%s,%s,%s)"""

    values = (supplier_id,total_amount,status)

    cursor.execute(query,values)
    conn.commit()

    print("successfull added !")

def view_urchases():
    query = """SELECT * FROM purchases"""

    cursor.execute(query,)
    result = cursor.fetchall()
    if result:
        for i in result:
            print(i)
    else:
        print("not found !")

def search_purchases():
    purchases_id = int(input("enter the id: "))

    query = """SELECT * FROM purchases
    WHERE purchase_id = %s"""

    values = (purchases_id,)
    cursor.execute(query,values)
    result = cursor.fetchall()
    if result:
        print("purchase info")
        print(result)
    else:
        print("not found !")

def view_purchase_details():
    purchases_id = int(input("enter the id: "))

    query = """SELECT p.purchase_id,
    p.supplier_id,
    s.supplier_name,
    s.conact_person,
    p.total_amount,
    p.purchase_date,
    p.status 
    FROM purchases p
    INNER JOIN suppliers s ON p.supplier_id  = s.supplier_id
    WHERE p.purchase_id = %s
    """

    cursor.execute(query,(purchases_id,))
    result = cursor.fetchone()
    if result:
        for i in result:
            print(i)
    else: 
        print("not found!")

def update_purchase():
    purchases_id = int(input("enter the purchases id: "))
    supplier_id = int(input("enter the supplier id: "))
    total_amount = float(input("enter total amount: "))
    status = input("enter the status: ")

    query = """SELECT purchase_id FROM purchases
    WHERE purchase_id = %s"""

    cursor.execute(query,(purchases_id,))
    result = cursor.fetchone()
    if result is None:
        print("not found !")
        return

    query = """UPDATE purchases
    SET supplier_id = %s, total_amount = %s, status = %s
    WHERE purchase_id = %s"""

    values = (supplier_id,total_amount,status,purchases_id)

    cursor.execute(query,values)
    conn.commit()
    print("update successfull !")

def update_purchases_status():
    purchase_id = int(input("enter the purchases id: "))
    status = input("enter the status: ")

    query = """SELECT purchase_id FROM purchases
    WHERE purchase_id = %s"""

    cursor.execute(query,(purchase_id,))
    result = cursor.fetchone()
    if result is None:
        print("not found !")
        return

    query = """UPDATE purchases
    SET status = %s
    WHERE purchase_id = %s"""

    values = (status,purchase_id)
    cursor.execute(query,values)
    conn.commit()
    print("update status sucess!")

def delete_purchases():
    purchase_id = int(input("enter the purchases id: "))

    query = """SELECT purchase_id FROM purchases
    WHERE purchase_id = %s"""

    cursor.execute(query,(purchase_id,))
    result = cursor.fetchone()
    if result is None:
        print("Not Found !")
        return

    query = """DELETE FROM purchases
    WHERE purchase_id = %s"""

    values = (purchase_id,)
    cursor.execute(query,values)
    conn.commit()
    print("delete successfull !")

def calculate_purchase_total():
    query = """SELECT SUM(total_amount) FROM purchases
    """
    cursor.execute(query,)
    result = cursor.fetchone()
    if result[0] is not None:
        print(result[0])
    else:
        print("Not Found !")


while True:
    print("===Manu Selected===")
    print("1. add purchase")
    print("2. view purchases")
    print("3. search purchase")
    print("4. view puchases details")
    print("5. update purchases")
    print("6. update status")
    print("7. delete purchases")
    print("8. total purchases")
    print("9. exite")

    choice = input("enter the choice: ")
    if choice == "1":
        add_purchases()
    elif choice == "2":
        view_urchases()
    elif choice == "3":
        search_purchases()
    elif choice == "4":
        view_purchase_details()
    elif choice == "5":
        update_purchase()
    elif choice == "6":
        update_purchases_status()
    elif choice == "7":
        delete_purchases()
    elif choice == "8":
        calculate_purchase_total()
    elif choice == "9":
        print("thank you !")
        break
    else:
        print("invalid choice !")



