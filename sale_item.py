from db import conn,cursor

def add_sale_item():
    try:
        sale_id = int(input("enter the sale id: "))
        product_id = int(input("enter the product id: "))
        quantity = int(input("enter quantity: "))

        query = """SELECT selling_price,quantity,product_id  FROM products 
        WHERE product_id = %s"""
        cursor.execute(query,(product_id,))
        result = cursor.fetchone()

        
    
        if result is None:
            print("product not found")
            return
        price = result[0]
        stack = result[1]
        if stack < quantity:
            print("low stack ")
            return
        if stack >= 0:
            print("positive value inset")
            return


        subtotal = price * quantity
        new_stack= stack - quantity 

        query = """UPDATE products
        SET quantity = %s
        WHERE product_id = %s"""

        values = (new_stack,product_id)
        cursor.execute(query,values)

        query = """INSERT INTO sale_item(sale_id,product_id,quantity,price,subtotal)
        VALUE(%s,%s,%s,%s,%s)"""

        values = (sale_id,product_id,quantity, price,subtotal)
        cursor.execute(query,values)
        conn.commit()
        print("product sale_item added")
    except:
        conn.rollback()
        print("faild")

def sale_view_history():

    try:
        query = """SELECT sale_item.sale_id,
        sale_item.product_id,
        products.product_name,
        sale_item.quantity,
        sale_item.price,
        sale_item.subtotal
        FROM sale_item
        JOIN products
        ON products.product_id = sale_item.product_id"""
        cursor.execute(query,)
        result=cursor.fetchall()
        for i in result:
              print(i)
    except:
        conn.rollback()
        print("faild")



add_sale_item()
sale_view_history()

cursor.close()
conn.close()