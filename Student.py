from connestion import con, cursor

def insert_student():

    stu_name = input("Enter Student Name = ")
    stu_gender = input("Enter Gender = ")
    stu_DOB = input("Enter DOB (YYYY-MM-DD) = ")
    stu_mo_no = input("Enter Mobile Number = ")
    stu_email = input("Enter Email = ")
    stu_semester = input("Enter Semester = ")
    course_id = int(input("Enter Course ID = "))

    query = """
    INSERT INTO Student
    (stu_name, stu_gender, stu_DOB, stu_mo_no, stu_email, stu_semester, course_id)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        stu_name,
        stu_gender,
        stu_DOB,
        stu_mo_no,
        stu_email,
        stu_semester,
        course_id
    )

    cursor.execute(query, values)
    con.commit()

    print("Student Added Successfully")
    
def show_student():

    query = "SELECT * FROM Student"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_student():

    stu_name = input("Enter Student Name = ")

    field = input("What do you want to update (stu_name, stu_gender, stu_email, stu_mo_no, stu_semester) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Student SET {field}=%s WHERE stu_name=%s"

    cursor.execute(query, (new_value, stu_name))
    con.commit()

    print("Student Updated Successfully")
    
def delete_student():

    stu_name = input("Enter Student Name = ")

    query = "DELETE FROM Student WHERE stu_name=%s"

    cursor.execute(query, (stu_name,))
    con.commit()

    print("Student Deleted Successfully")

while True:
    print("\nstudent menu")
    print("1. Insert student")
    print("2. Show student")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_student()
    elif choice == 2:
        show_student()
    elif choice == 3:
        update_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")