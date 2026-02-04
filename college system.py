import mysql.connector as mysql

db = mysql.connect(host="localhost",user="root",password="",database="test")
command_handler = db.cursor(buffered=True)

def admin_session():
    while 1:
        print("")
        print("Admin Menu")
        print("1. Register New Student")
        print("2. Register New Teacher")
        print("3. Delete New Student")
        print("4. Delete New Teacher")
        print("5. Logout")

        user_option = input(str("Select your option : "))
        if user_option == "1":
            print("Register New Student")
            username = input(str("Student Username : "))
            password = input(str("Student Password : "))
            query_values = (username, password) #for inserting values in database
            command_handler.execute("INSERT INTO users(username,password,status) VALUES(%s,%s,'Student')",query_values)
            db.commit()
            print("Student " + username + " registered successfully.")
        elif user_option == "2":
            print("Register New Teacher")
            username = input(str("Student Username : "))
            password = input(str("Student Password : "))
            query_values = (username, password) #for inserting values in database
            command_handler.execute("INSERT INTO users(username,password,status) VALUES(%s,%s,'Teacher')",query_values)
            db.commit()
            print("Teacher " + username + " registered successfully.")
        elif user_option == "3": 
            print("Delete Existing Student")
            username = input(str("Student Username : "))
            query_values = (username,"Student")
            command_handler.execute("Delete from users where username = %s and status = %s",query_values)
            db.commit()
            if command_handler.rowcount < 1:
                print("User not found")
            else:
                print(username + " Deleted Successfully...")
        elif user_option == "4":
            print("Delete Existing Teacher")
            username = input(str("Teacher Username : "))
            query_values = (username,"Teacher")
            command_handler.execute("Delete from users where username = %s and status = %s",query_values)
            db.commit()
            if command_handler.rowcount < 1:
                print("User not found")
            else:
                print(username + " Deleted Successfully...")
        elif user_option == "5":
            print("Logging Out")
            break
        else:
            print("Choose the correct option !")

def authorise_admin():
    print("")
    print("Admin Authorisation....")
    print("")
    username = input(str("Enter Username : "))
    password = input(str("Enter Password : "))
    if username == "admin":
        if password == "123":
            print("Session Started....")
            admin_session()
        else:
            print("Incorrect password!")
    else:
        print("Enter proper login details!")

def main():
    while 1:
        print("Welcome to College System..")
        print("")
        print("1. Login as Teacher")
        print("2. Login as Student")
        print("3. Login as Admin")

        user_option = input(str("Please select login option : "))
        if user_option == "1":
            print("Teacher Login")
        elif user_option == "2":
            print("Student Login")
        elif user_option == "3":
            authorise_admin()
        else:
            print("No Login option selected")

main()
