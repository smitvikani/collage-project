from connestion import con, cursor

def insert_collage():

    collage_name = input("Enter college name = ")
    collage_address = input("Enter college address = ")
    mo_no = input("Enter college mobile number = ")
    co_gmail = input("Enter college gmail = ")

    query = """
    INSERT INTO collage
    (collage_name, collage_address, mo_no, co_gmail)
    VALUES (%s, %s, %s, %s)
    """

    values = (collage_name, collage_address, mo_no, co_gmail)

    cursor.execute(query, values)
    con.commit()

    print("College Added Successfully ")




def show_collage():
    query = "SELECT * FROM collage"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)




def update_collage():

    old_name = input("Enter College Name = ")

    field = input("Enter Field (collage_name, collage_address, mo_no, co_gmail) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE collage SET {field}=%s WHERE collage_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("College Updated Successfully")






def delete_collage():

    collage_name = input("Enter College Name = ")

    query = "DELETE FROM collage WHERE collage_name=%s"

    cursor.execute(query, (collage_name,))
    con.commit()

    print("College Deleted Successfully")



while True:

    print("\n1. Insert College")
    print("2. Show College")
    print("3. Update College")
    print("4. Delete College")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_collage()
    elif choice == 2:
        show_collage()
    elif choice == 3:
        update_collage()
    elif choice == 4:
        delete_collage()
    elif choice == 5:
        break
    else:
        print("Invalid Choice")