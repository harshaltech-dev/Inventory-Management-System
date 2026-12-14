from db import conn,cursor

def add_stock_history():
    product_id = int(input("enter the product id: "))
    transacton_type = input("enter the transaction type: ")
    quantity = int(input("enter the quantity: "))
    remark = input("enter the remark: ")

    if transacton_type != "IN" and transacton_type != "OUT":
        print("ONLY IN AND OUT ")
        return

    query = """SELECT product_id FROM products
    WHERE product_id = %s"""

    cursor.execute(query,(product_id,))
    result = cursor.fetchone()
    if result[0] is None:
        print("Not Found !")
        return

    query = """INSERT INTO stock_history(product_id,transaction_type,quantity,remarks)
    VALUES(%s,%s,%s,%s)"""

    values = (product_id,transacton_type,quantity,remark)
    cursor.execute(query,values)
    conn.commit()
    print("add the history !")

def view_stock_history():

    query = """SELECT * FROM stock_history"""

    cursor.execute(query,)
    result = cursor.fetchall() 
    if result:
        for i in result:
            for j in i:
                print(j)
    else:
        print("NOT FOUND !")

def product_stock_history():

    product_id = int(input("enter the product id: "))

    query = """SELECT * FROM stock_history
    WHERE product_id = %s"""

    cursor.execute(query,(product_id,))
    result = cursor.fetchone()
    if result is None:
        print("NOT FOUND !")
        return
    for i in result:
        print(i)

def filter_stock_history():
    type_name = input("enter the transaction type: ")

    query = """SELECT * FROM stock_history
    WHERE transaction_type = %s"""

    cursor.execute(query,(type_name,))
    result = cursor.fetchall()
    if result:
        for i in result:
            print(i)
    else:
        print("NOT FOUND !")

while True:
    print("==========")
    print("1. add stock history")
    print("2. view stock history")
    print("3. id stock history")
    print("4. IN & OUT  stock history")
    print("5. exit ")

    choice = input("enter the choice: ")
    if choice == "1":
        add_stock_history()
    elif choice == "2":
        view_stock_history()
    elif choice == "3":
        product_stock_history()
    elif choice == "4":
        filter_stock_history()
    elif choice == "5":
        print("THANK YOU !")
        break
    else:
        print("invalid choice ")