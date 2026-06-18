from connestion import con, cursor

def insert_course():

    course_name = input("Enter Course Name = ")
    duration = input("Enter Duration = ")
    fees = int(input("Enter Fees = "))
    dept_id = int(input("Enter Department ID = "))

    query = """
    INSERT INTO Course
    (course_name, Duration, fees, dept_id)
    VALUES (%s, %s, %s, %s)
    """

    values = (course_name, duration, fees, dept_id)

    cursor.execute(query, values)
    con.commit()

    print("Course Added Successfully")




def show_course():

    query = "SELECT * FROM Course"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_course():

    old_name = input("Enter Course Name = ")

    field = input("Enter Field (course_name, Duration, fees, dept_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Course SET {field}=%s WHERE course_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("Course Updated Successfully")
    
def delete_course():

    course_name = input("Enter Course Name = ")

    query = "DELETE FROM Course WHERE course_name=%s"

    cursor.execute(query, (course_name,))
    con.commit()

    print("Course Deleted Successfully")

while True:

    print("\n===== Course Menu =====")
    print("1. Insert Course")
    print("2. Show Course")
    print("3. Update Course")
    print("4. Delete Course")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_course()
    elif choice == 2:
        show_course()
    elif choice == 3:
        update_course()
    elif choice == 4:
        delete_course()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")