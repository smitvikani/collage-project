from connestion import con, cursor

def insert_attendance():

    Attendance_date = input("Enter Attendance Date (YYYY-MM-DD) = ")
    stu_id = int(input("Enter Student ID = "))
    sub_id = int(input("Enter Subject ID = "))

    query = """
    INSERT INTO Attendance
    (Attendance_date, stu_id, sub_id)
    VALUES (%s, %s, %s)
    """

    values = (Attendance_date, stu_id, sub_id)

    cursor.execute(query, values)
    con.commit()

    print("Attendance Added Successfully")
    
def show_attendance():

    query = "SELECT * FROM Attendance"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_attendance():

    old_date = input("Enter Old Date = ")

    field = input("Enter Field (Attendance_date, stu_id, sub_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Attendance SET {field}=%s WHERE Attendance_date=%s"

    cursor.execute(query, (new_value, old_date))
    con.commit()

    print("Attendance Updated Successfully")
    
def delete_attendance():

    Attendance_date = input("Enter Attendance Date (YYYY-MM-DD) = ")

    query = "DELETE FROM Attendance WHERE Attendance_date=%s"

    cursor.execute(query, (Attendance_date,))
    con.commit()

    print("Attendance Deleted Successfully")
    
if __name__ == "__main__":
    while True:

        print("\nAttendance menu")
        print("1. Insert Attendance")
        print("2. Show Attendance")
        print("3. Update Attendance")
        print("4. Delete Attendance")
        print("5. Exit")

        choice = int(input("Enter Choice = "))

        if choice == 1:
            insert_attendance()
        elif choice == 2:
            show_attendance()
        elif choice == 3:
            update_attendance()
        elif choice == 4:
            delete_attendance()
        elif choice == 5:
            print("Thank You")
            break
        else:
            print("Invalid Choice")