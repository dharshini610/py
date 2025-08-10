from tabulate import tabulate
import mysql.connector

# MySQL connection setup
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="virat",
    database="python_db1"
)

# INSERT FUNCTION
def insert(NAME, AGE, CITY):
    res = con.cursor()
    sql = "INSERT INTO users(name, age, city) VALUES (%s, %s, %s)"
    user = (NAME, AGE, CITY)
    res.execute(sql, user)
    con.commit()
    print("✅ Data inserted successfully!")

# UPDATE FUNCTION (optional to implement later)
def update(NAME, AGE, CITY):
    print("⚠️ Update function not implemented yet.")

# SELECT FUNCTION
def select():
    res = con.cursor()
    sql = "SELECT ID, NAME, AGE, CITY FROM users"
    res.execute(sql)
    result = res.fetchall()
    print("\n📋 User Data:")
    print(tabulate(result, headers=["ID", "NAME", "AGE", "CITY"]))
    print()

# DELETE FUNCTION (optional to implement later)
def delete(ID):
    print("⚠️ Delete function not implemented yet.")

# MENU LOOP
while True:
    print("\n======= USER MENU =======")
    print("1. Insert data")
    print("2. Update data")
    print("3. Select data")
    print("4. Delete data")
    print("5. Exit")
    print("=========================")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter your name: ")
        age = input("Enter your age: ")
        city = input("Enter your city: ")
        insert(name, age, city)

    elif choice == 2:
        name = input("Enter new name: ")
        age = input("Enter new age: ")
        city = input("Enter new city: ")
        update(name, age, city)

    elif choice == 3:
        select()

    elif choice == 4:
        id = input("Enter ID to delete: ")
        delete(id)

    elif choice == 5:
        print("👋 Exiting program. Goodbye!")
        break

    else:
        print("❌ Invalid choice. Try again!")
