from connestion import con, cursor

def insert_library():

    libary_name = input("Enter Library Name = ")
    librarian_name = input("Enter Librarian Name = ")
    collage_id = int(input("Enter College ID = "))

    query = """
    INSERT INTO Library
    (libary_name, librarian_name, collage_id)
    VALUES (%s, %s, %s)
    """

    values = (libary_name, librarian_name, collage_id)

    cursor.execute(query, values)
    con.commit()

    print("Library Added Successfully")


def show_library():

    query = "SELECT * FROM Library"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)


def update_library():

    old_name = input("Enter Library Name = ")

    field = input("Enter Field (libary_name, librarian_name, collage_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Library SET {field}=%s WHERE libary_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("Library Updated Successfully")


def delete_library():

    libary_name = input("Enter Library Name = ")

    query = "DELETE FROM Library WHERE libary_name=%s"

    cursor.execute(query, (libary_name,))
    con.commit()

    print("Library Deleted Successfully")


while True:

    print("\nLibrary Menu")
    print("1. Insert Library")
    print("2. Show Library")
    print("3. Update Library")
    print("4. Delete Library")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_library()
    elif choice == 2:
        show_library()
    elif choice == 3:
        update_library()
    elif choice == 4:
        delete_library()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")