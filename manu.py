
from db import conn,cursor

while True :
    print("======== INVENTORY MANAGAGMENT=====")
    print("1.add poduct")
    print("2.view product")
    print("3.udate product")
    print("4.delete products")
    print("5.search id view products")
    print("6.low stock")
    print("6.exite")

    
    choice = input("enter the choice : ")
    if choice == "1":
        product_name = input("enter the product name : ")
        category = input("enter the category :  ")
        purchase_price = float(input("enter the price: "))
        selling_price = float(input("enter the selling price: "))
        quantity = int(input("enter the quantity: "))
        reorder_level = int(input("enter the reorder: "))
       

        #insert the products 
        query = """INSERT INTO products(product_name,category,purchase_price, 
        selling_price,quantity,reorder_level)
        VALUE(%s,%s,%s,%s,%s,%s)"""

        values = (product_name,category,purchase_price,selling_price,
                  quantity,reorder_level)
        cursor.execute(query,values)
        conn.commit()
       
    elif choice == "2":
       cursor.execute("SELECT * FROM products")
       result = cursor.fetchall()
       for i in result:
           print(i)

    elif choice == "3":
        product_id = input("enter the product id: ")
        quantity = int(input("enter the update quantity: "))

        query = """UPDATE  products
        SET quantity = %s 
        WHERE product_id = %s"""

        values = (quantity,product_id)
        cursor.execute(query,values)
        conn.commit()

        print("successfull update")

    elif choice == "4":
       product_id = int(input("enter the delete product id: "))
       query = """DELETE FROM products
       WHERE product_id = %s"""
       values = (product_id,)
       cursor.execute(query,values)
       conn.commit()
    elif choice == "5":
        product_id = int(input("enter the id: "))
        query = """SELECT * FROM products
        WHERE product_id = %s"""
        values = (product_id,)
        cursor.execute(query,values)
        result = cursor.fetchall()
        conn.commit()
        for i in result:
            print(i)
    elif choice == "6":
        
        query = """SELECT * FROM products
        WHERE quantity <= reorder_level"""

        cursor.execute(query)
        result = cursor.fetchall()

        if result:
            print("===== LOW STOCK PRODUCTS =====")
            for i in result:
                print(i)
            else:
                print("No low stock products")    
    elif choice == "7":
        print("thank you ! ")
        break
    else:
        print("invalide choice")
cursor.close()
conn.close()