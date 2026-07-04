import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()


# Add User
def add_user():

    name = input("Enter Name: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")

    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    if cursor.fetchone():
        print("\n❌ Email already exists.")
        return

    cursor.execute("SELECT * FROM users WHERE phone=?", (phone,))
    if cursor.fetchone():
        print("\n❌ Phone number already exists.")
        return

    cursor.execute(
        "INSERT INTO users(name,email,phone) VALUES(?,?,?)",
        (name, email, phone)
    )

    conn.commit()

    print("\n✅ User Added Successfully!")


# View Users
def view_users():

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    if len(users) == 0:
        print("\nNo Records Found!")
        return

    print("\n========== USER LIST ==========\n")

    for user in users:

        print("ID    :", user[0])
        print("Name  :", user[1])
        print("Email :", user[2])
        print("Phone :", user[3])
        print("------------------------------")


# Search User
def search_user():

    email = input("Enter Email to Search: ")

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()

    if user:

        print("\nUser Found\n")

        print("ID    :", user[0])
        print("Name  :", user[1])
        print("Email :", user[2])
        print("Phone :", user[3])

    else:

        print("\n❌ User Not Found!")


# Update User
def update_user():

    user_id = input("Enter User ID: ")

    cursor.execute(
        "SELECT * FROM users WHERE id=?",
        (user_id,)
    )

    if cursor.fetchone() is None:

        print("\n❌ User Not Found!")
        return

    new_name = input("New Name: ")
    new_email = input("New Email: ")
    new_phone = input("New Phone: ")

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND id!=?",
        (new_email, user_id)
    )

    if cursor.fetchone():

        print("\n❌ Email already exists.")
        return

    cursor.execute(
        "SELECT * FROM users WHERE phone=? AND id!=?",
        (new_phone, user_id)
    )

    if cursor.fetchone():

        print("\n❌ Phone already exists.")
        return

    cursor.execute(
        """
        UPDATE users
        SET name=?,
            email=?,
            phone=?
        WHERE id=?
        """,
        (
            new_name,
            new_email,
            new_phone,
            user_id
        )
    )

    conn.commit()

    print("\n✅ User Updated Successfully!")


# Delete User
def delete_user():

    user_id = input("Enter User ID to Delete: ")

    cursor.execute(
        "SELECT * FROM users WHERE id=?",
        (user_id,)
    )

    if cursor.fetchone() is None:

        print("\n❌ User Not Found!")
        return

    cursor.execute(
        "DELETE FROM users WHERE id=?",
        (user_id,)
    )

    conn.commit()

    print("\n✅ User Deleted Successfully!")


# Main Menu
while True:

    print("\n===================================")
    print(" DATA REDUNDANCY REMOVAL SYSTEM")
    print("===================================")

    print("1. Add User")
    print("2. View Users")
    print("3. Search User")
    print("4. Update User")
    print("5. Delete User")
    print("6. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":

        add_user()

    elif choice == "2":

        view_users()

    elif choice == "3":

        search_user()

    elif choice == "4":

        update_user()

    elif choice == "5":

        delete_user()

    elif choice == "6":

        print("\nThank You!")
        break

    else:

        print("\n❌ Invalid Choice!")

conn.close()