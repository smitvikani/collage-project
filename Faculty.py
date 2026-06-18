from connestion import con, cursor

def insert_faculty():

    faculty_name = input("Enter Faculty Name = ")
    subject_id = int(input("Enter Subject ID = "))
    subject_name = input("Enter Subject Name = ")
    qualification = input("Enter Qualification = ")
    experince = input("Enter Experience = ")
    salary = int(input("Enter Salary = "))
    sub_id = int(input("Enter Sub ID = "))

    query = """
    INSERT INTO Faculty
    (faculty_name, subject_id, subject_name, qualification, experince, salary, sub_id)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        faculty_name,
        subject_id,
        subject_name,
        qualification,
        experince,
        salary,
        sub_id
    )

    cursor.execute(query, values)
    con.commit()

    print("Faculty Added Successfully")

def show_faculty():

    query = "SELECT * FROM Faculty"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_faculty():

    old_name = input("Enter Faculty Name = ")

    field = input("Enter Field (faculty_name, subject_id, subject_name, qualification, experince, salary, sub_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Faculty SET {field}=%s WHERE faculty_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("Faculty Updated Successfully")
    
def delete_faculty():

    faculty_name = input("Enter Faculty Name = ")

    query = "DELETE FROM Faculty WHERE faculty_name=%s"

    cursor.execute(query, (faculty_name,))
    con.commit()

    print("Faculty Deleted Successfully")
    
while True:

    print("\n===== Faculy Menu =====")
    print("1. Insert faculty ")
    print("2. Show faculty")
    print("3. Update faculty")
    print("4. Delete faculty")
    print("5. Exit")
    
    choice = int(input("Enter choice : "))

    if choice == 1:
        insert_faculty()
    elif choice == 2:
        show_faculty()
    elif choice == 3:
        update_faculty()
    elif choice == 4:
        delete_faculty()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")