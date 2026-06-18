from connestion import con, cursor

def insert_book():

    book_name = input("Enter Book Name = ")
    author = input("Enter Author Name = ")
    price = int(input("Enter Price = "))
    libary_id = int(input("Enter Library ID = "))

    query = """
    INSERT INTO Book
    (book_name, author, price, libary_id)
    VALUES (%s, %s, %s, %s)
    """

    values = (book_name, author, price, libary_id)

    cursor.execute(query, values)
    con.commit()

    print("Book Added Successfully")
    
def show_book():

    query = "SELECT * FROM Book"

    cursor.execute(query)

    data = cursor.fetchall()

    for row in data:
        print(row)
        
def update_book():

    old_name = input("Enter Book Name = ")

    field = input("Enter Field (book_name, author, price, libary_id) = ")

    new_value = input("Enter New Value = ")

    query = f"UPDATE Book SET {field}=%s WHERE book_name=%s"

    cursor.execute(query, (new_value, old_name))
    con.commit()

    print("Book Updated Successfully")

def delete_book():

    book_name = input("Enter Book Name = ")

    query = "DELETE FROM Book WHERE book_name=%s"

    cursor.execute(query, (book_name,))
    con.commit()

    print("Book Deleted Successfully")

if __name__ == "__main__":
    while True:

        print("\nBook Menu")
        print("1. Insert Book")
        print("2. Show Book")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Exit")

        choice = int(input("Enter Choice = "))

        if choice == 1:
            insert_book()
        elif choice == 2:
            show_book()
        elif choice == 3:
            update_book()
        elif choice == 4:
            delete_book()
        elif choice == 5:
            print("Thank You")
            break
        else:
            print("Invalid Choice")