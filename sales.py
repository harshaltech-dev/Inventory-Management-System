from db import conn,cursor

def sales():
    costmore_name = input("enter the name: ")
    total_amount = float(input("enter the amount: "))
    payment_method = input("enter the payment method: ").lower()

    method = ""
    if payment_method == "cash":
        method = "cash"
    elif payment_method == "upi":
        method = "UPI"
    elif payment_method == "card":
        method = "card"
    else:
        print("not valide")
        return

    if costmore_name == " ":
        print("empty space not requrid")
        return


    

    query = """INSERT INTO sales(coutomer_name,toal_amount,payment_method,status)
    VALUE(%s,%s,%s,%s)"""

    values = (costmore_name,total_amount,method,"Pending")
    cursor.execute(query,values)
    conn.commit()

    sale_id = cursor.lastrowid
    print("sale_id",sale_id)

    


def update_sale_total():
    sale_id = int(input("enter the sale id: "))

    query = """SELECT SUM(subtotal) FROM sale_item
    WHERE sale_id = %s"""
    cursor.execute(query,(sale_id,))
    result = cursor.fetchone()
    if result is None:
        print("product is not found")
        return
    total = result[0]

    query ="""update sales
    SET toal_amount = %s
    WHERE sale_id = %s"""
    values = (total,sale_id)
    cursor.execute(query,values)
    conn.commit()
    print("update total")

def view_sales():
    cursor.execute("SELECT * FROM sales")
    result = cursor.fetchall()
    for i in result:
        print(i)

def view_sale_details():
    sale_id = int(input("enter the sale id: "))

    query = """SELECT coutomer_name,sale_date,toal_amount,payment_method,status FROM sales
    WHERE sale_id = %s"""
    cursor.execute(query,(sale_id,))
    coustmore = cursor.fetchone()
    if coustmore is None:
        print("product not found")
        return
    for i in coustmore:
        print(i)


    query = """SELECT p.product_id, p.product_name, si.quantity, p.selling_price,
    si.subtotal FROM sale_item si
    INNER JOIN products p ON si.product_id = p.product_id
    WHERE si.sale_id = %s;
    """
    cursor.execute(query,(sale_id,))
    result = cursor.fetchall()
    if result is None:
        print("not found !")
        return
    for j in result:
        print(j)

def delete_sales():
    sale_id = int(input("enter the sale id: "))

    query = """SELECT sale_id FROM sales
    WHERE sale_id = %s"""
    cursor.execute(query,(sale_id,))
    sale_Id = cursor.fetchone()
    if  not sale_Id:
        print("not found")
        return
    result = sale_Id[0]

    query = """DELETE FROM sale_item
    WHERE sale_id = %s"""
    value = (result,)
    cursor.execute(query,value)
    


    query = """DELETE FROM sales
    WHERE sale_id = %s"""
    value = (result,)
    cursor.execute(query,value)
    conn.commit()
    print("sucessful delete")

def sales_status_update():
    sale_id = int(input("enter the sale id: "))
    status = input("enter the status: ")

    query = """SELECT sale_id FROM sales
    WHERE sale_id = %s"""
    cursor.execute(query,(sale_id,))
    result = cursor.fetchone()
    if result is None:
        print("dont's match id pls try agian")
        return
    query = """UPDATE sales
    SET status = %s
    WHERE sale_id = %s"""
    values = (status,sale_id)
    cursor.execute(query,values)
    conn.commit()
    print("update successfull")
    




 
while True:
    print("===SALES SYSTEM===")
    print("1.add the sales")
    print("2.update sales")
    print("3.view sales")
    print("4.sale details")
    print("5.delete")
    print("6.update status")
    print("7.exite")

    choice = input("enter the choice: ")
    if choice == "1":
        sales()

    elif choice == "2":
        update_sale_total()
    elif choice == "3":
        view_sales()
    elif choice == "4":
        view_sale_details()
    elif choice == "5":
        delete_sales()
    elif choice == "6":
        sales_status_update()
    elif choice == "7":
        print("THANK YOU !")
        break
    else:
        print("incrrect choice")  
    

cursor.close()
conn.close()