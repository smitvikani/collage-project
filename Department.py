from connestion import con, cursor

def insert_department():

    dept_name = input("Enter Department Name = ")
    hod_name = input("Enter HOD Name = ")
    collage_id = int(input("Enter College ID = "))

    query = """
    INSERT INTO Department
    (dept_name, hod_name, collage_id)
    VALUES (%s, %s, %s)
    """

    values = (dept_name, hod_name, collage_id)

    cursor.execute(query, values)
    con.commit()

    print("Department Added Successfully")



def show_department():

    query = "SELECT * FROM Department"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)



def update_department():

    old_name = input("Enter Department Name = ")

    field = input("Enter Field (dept_name, hod_name, collage_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Department SET {field}=%s WHERE dept_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("Department Updated Successfully")


def delete_department():

    dept_name = input("Enter Department Name = ")

    query = "DELETE FROM Department WHERE dept_name=%s"

    cursor.execute(query, (dept_name,))
    con.commit()

    print("Department Deleted Successfully")



while True:

    print("\n===== Department Menu =====")
    print("1. Insert Department")
    print("2. Show Department")
    print("3. Update Department")
    print("4. Delete Department")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_department()
    elif choice == 2:
        show_department()
    elif choice == 3:
        update_department()
    elif choice == 4:
        delete_department()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")