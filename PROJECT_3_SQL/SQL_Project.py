import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="xyz"
    )

    cursor = db.cursor()
    print("Database connected successfully")

   
    def insertdata():
        name = input("Enter your name: ")
        sub = input("Enter your subject: ")
        marks = int(input("Enter your marks: "))

        sql = "INSERT INTO school (name, sub, marks) VALUES (%s, %s, %s)"
        val = (name, sub, marks)

        cursor.execute(sql, val)
        db.commit()
        print("Data inserted successfully")

    def updatedata():
        id = int(input("Enter ID to update: "))
        name = input("Enter new name: ")

        sql = "UPDATE school SET name = %s WHERE id = %s"
        val = (name, id)

        cursor.execute(sql, val)
        db.commit()
        print("Data updated successfully")

   
    def deletedata():
        id = int(input("Enter ID to delete: "))

        sql = "DELETE FROM school WHERE id = %s"
        val = (id,)

        cursor.execute(sql, val)
        db.commit()
        print("Data deleted successfully")

   
    def viewdata():
        cursor.execute("SELECT * FROM school")
        for row in cursor.fetchall():
            print(row)

   
    while True:
        print("\n--- MENU ---")
        print("1. Insert")
        print("2. Update")
        print("3. Delete")
        print("4. View")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            insertdata()
        elif choice == "2":
            updatedata()
        elif choice == "3":
            deletedata()
        elif choice == "4":
            viewdata()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice")

except mysql.connector.Error as err:
    print("Database not connected:", err)

finally:
    cursor.close()
    db.close()
    print("Database connection closed")