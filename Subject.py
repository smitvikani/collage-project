from connestion import con, cursor

def insert_subject():

    sub_name = input("Enter Subject Name = ")
    credits = int(input("Enter Credits = "))
    semester = input("Enter Semester = ")
    course_id = int(input("Enter Course ID = "))

    query = """
    INSERT INTO Subject
    (sub_name, credits, semester, course_id)
    VALUES (%s, %s, %s, %s)
    """

    values = (sub_name, credits, semester, course_id)

    cursor.execute(query, values)
    con.commit()

    print("Subject Added Successfully")
    
def show_subject():

    query = "SELECT * FROM Subject"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_subject():

    old_name = input("Enter Subject Name = ")

    field = input("Enter Field (sub_name, credits, semester, course_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Subject SET {field}=%s WHERE sub_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("Subject Updated Successfully")
    
def delete_subject():

    sub_name = input("Enter Subject Name = ")

    query = "DELETE FROM Subject WHERE sub_name=%s"

    cursor.execute(query, (sub_name,))
    con.commit()

    print("Subject Deleted Successfully")
    
while True:

    print("\nSubject department")
    print("1. Insert Subject")
    print("2. Show Subject")
    print("3. Update Subject")
    print("4. Delete Subject")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_subject()
    elif choice == 2:
        show_subject()
    elif choice == 3:
        update_subject()
    elif choice == 4:
        delete_subject()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")