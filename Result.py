from connestion import con, cursor

def insert_result():

    marks = int(input("Enter Marks = "))
    grade = input("Enter Grade = ")
    stud_id = int(input("Enter Student ID = "))
    exam_id = int(input("Enter Exam ID = "))

    query = """
    INSERT INTO Result
    (marks, grade, stud_id, exam_id)
    VALUES (%s, %s, %s, %s)
    """

    values = (marks, grade, stud_id, exam_id)

    cursor.execute(query, values)
    con.commit()

    print("Result Added Successfully")
    
def show_result():

    query = "SELECT * FROM Result"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_result():

    old_grade = input("Enter Grade = ")

    field = input("Enter Field (marks, grade, stud_id, exam_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Result SET {field}=%s WHERE grade=%s"

    cursor.execute(query, (new_value, old_grade))
    con.commit()

    print("Result Updated Successfully")

def delete_result():

    grade = input("Enter Grade = ")

    query = "DELETE FROM Result WHERE grade=%s"

    cursor.execute(query, (grade,))
    con.commit()

    print("Result Deleted Successfully")
    
while True:

    print("\nResult menu")
    print("1. Insert Result")
    print("2. Show Result")
    print("3. Update Result")
    print("4. Delete Result")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_result()
    elif choice == 2:
        show_result()
    elif choice == 3:
        update_result()
    elif choice == 4:
        delete_result()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")