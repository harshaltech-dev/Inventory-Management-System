from db import conn,cursor

def register_user():
    userName = input("enter the user name: ")
    password = input("enter the password: ")

    query = """INSERT INTO users(username,password)
    VALUES(%s,%s)"""

    values = (userName,password)
    cursor.execute(query,values)
    conn.commit()
    print("Register is success")

def login_user():
    username = input("enter the username: ")
    password = input("enter the password: ")

    query = """SELECT username,password FROM users
    WHERE username = %s"""
    cursor.execute(query,(username,))
    result = cursor.fetchone()
    if result:
        if result[0] != username:
            print("username invalide !")
            return
        if result[1] != password:
            print("password worng !")
            return
        else:
            print("=login success")
    else:
        print("not found !")

def view_users():

    query = """SELECT * FROM users"""

    cursor.execute(query,)
    result = cursor.fetchall()
    if result :
        for i in result:
            for j in i:
                print(j)
    else:
        print("empty users table")

def update_user():
    usrname = input("enter the user name: ")
    password = input("enter the password: ")
    query = """SELECT username FROM users
    WHERE username = %s"""

    cursor.execute(query,(usrname,))
    result = cursor.fetchone()
    if result is  None:
        print("invalide username ")
        return
    query = """UPDATE users
    SET password = %s
    WHERE username = %s"""

    Values = (password,usrname)
    cursor.execute(query,Values)
    conn.commit()
    print("update successfull")

def delete_user():
    username = input("enter the username: ")
    password = input("enter the password: ")

    query = """SELECT username,password FROM users
    WHERE username = %s and password = %s"""

    cursor.execute(query,(username,password,))
    result = cursor.fetchone()
    if result is  None:
        print("NOT Register")
        return
    query = """DELETE FROM users
    WHERE username = %s"""
    cursor.execute(query,(username,))
    conn.commit()
    print("delete users")

while True:
    print("=========")
    print("1. Register users")
    print("2. login users")
    print("3. view users")
    print("4. update users")
    print("5. delete users")
    print("6. exit")

    choice = input("enter the choice: ")
    if choice == "1":
        register_user()
    elif choice == "2":
        login_user()
    elif choice == "3":
        view_users()
    elif choice == "4":
        update_user()
    elif choice == "5":
        delete_user()
    elif choice == "6":
        print("THANK YOU !")
        break
    else:
        print("invalide choice")






     