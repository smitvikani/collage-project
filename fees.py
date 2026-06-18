from connestion import con, cursor

def insert_fees():

    fees_amount = int(input("Enter Fees Amount = "))
    payment_date = input("Enter Payment Date (YYYY-MM-DD) = ")
    payment_stuats = input("Enter Payment Status = ")
    stud_id = int(input("Enter Student ID = "))

    query = """
    INSERT INTO Fees
    (fees_amount, payment_date, payment_stuats, stud_id)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        fees_amount,
        payment_date,
        payment_stuats,
        stud_id
    )

    cursor.execute(query, values)
    con.commit()

    print("Fees Added Successfully")
    
def show_fees():

    query = "SELECT * FROM Fees"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)

def update_fees():

    old_date = input("Enter Payment Date (YYYY-MM-DD) = ")

    field = input("Enter Field (fees_amount, payment_date, payment_stuats, stud_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Fees SET {field}=%s WHERE payment_date=%s"

    cursor.execute(query, (new_value, old_date))
    con.commit()

    print("Fees Updated Successfully")
    
def delete_fees():

    status = input("Enter Payment Status = ")

    query = "DELETE FROM Fees WHERE payment_stuats=%s"

    cursor.execute(query, (status,))
    con.commit()

    print("Fees Deleted Successfully")
    
while True:

    print("\nFees menu")
    print("1. Insert Fees")
    print("2. Show Fees")
    print("3. Update Fees")
    print("4. Delete Fees")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_fees()
    elif choice == 2:
        show_fees()
    elif choice == 3:
        update_fees()
    elif choice == 4:
        delete_fees()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")