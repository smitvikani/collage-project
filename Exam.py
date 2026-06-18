from connestion import con, cursor

def insert_exam():

    exam_name = input("Enter Exam Name = ")
    totle_marks = int(input("Enter Total Marks = "))
    sub_id = int(input("Enter Subject ID = "))

    query = """
    INSERT INTO Exam
    (exam_name, totle_marks, sub_id)
    VALUES (%s, %s, %s)
    """

    values = (exam_name, totle_marks, sub_id)

    cursor.execute(query, values)
    con.commit()

    print("Exam Added Successfully")
    
def show_exam():

    query = "SELECT * FROM Exam"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_exam():

    old_name = input("Enter Exam Name = ")

    field = input("Enter Field (exam_name, totle_marks, sub_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Exam SET {field}=%s WHERE exam_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("Exam Updated Successfully")
    
def delete_exam():

    exam_name = input("Enter Exam Name = ")

    query = "DELETE FROM Exam WHERE exam_name=%s"

    cursor.execute(query, (exam_name,))
    con.commit()

    print("Exam Deleted Successfully")
    
while True:

    print("\nExam menu")
    print("1. Insert exam")
    print("2. Show exam")
    print("3. Update exam")
    print("4. Delete exam")
    print("5. Exit")

    choice = int(input("Enter Choice = "))

    if choice == 1:
        insert_exam()
    elif choice == 2:
        show_exam()
    elif choice == 3:
        update_exam()
    elif choice == 4:
        delete_exam()
    elif choice == 5:
        print("Thank You")
        break
    else:
        print("Invalid Choice")