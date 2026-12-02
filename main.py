import os
import mysql.connector
from mysql.connector import Error
from datetime import date

conn = None
cursor = None


def connect_db():
    """Connect to the TiDB Cloud MySQL-compatible database using environment variables."""
    required = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME", "DB_SSL_CA"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            "Missing environment variables: " + ", ".join(missing) +
            ". See the README for setup instructions."
        )

    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        port=int(os.getenv("DB_PORT", "4000")),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        ssl_ca=os.environ["DB_SSL_CA"],
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        connection_timeout=15,
    )


def add_student():
    name = input("Student Name: ")
    cls = input("Class: ")
    cursor.execute(
        "INSERT INTO students (name, class) VALUES (%s, %s)", (name, cls)
    )
    conn.commit()
    print("Student added!")


def view_students():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)


def add_book():
    title = input("Book Title: ")
    author = input("Author: ")
    cursor.execute(
        "INSERT INTO books (title, author) VALUES (%s, %s)", (title, author)
    )
    conn.commit()
    print("Book added!")


def view_books():
    cursor.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        print(row)


def issue_book():
    student_id = int(input("Student ID: "))
    book_id = int(input("Book ID: "))
    cursor.execute(
        "UPDATE books SET available=FALSE "
        "WHERE book_id=%s AND available=TRUE",
        (book_id,),
    )
    if cursor.rowcount == 0:
        conn.rollback()
        print("Book not available!")
        return

    cursor.execute(
        "INSERT INTO issue (student_id, book_id, issue_date) VALUES (%s, %s, %s)",
        (student_id, book_id, date.today()),
    )
    conn.commit()
    print("Book issued!")


def return_book():
    book_id = int(input("Book ID: "))
    cursor.execute(
        "UPDATE issue SET return_date=%s "
        "WHERE book_id=%s AND return_date IS NULL",
        (date.today(), book_id),
    )
    if cursor.rowcount == 0:
        conn.rollback()
        print("No active issue record found for that book.")
        return

    cursor.execute(
        "UPDATE books SET available=TRUE WHERE book_id=%s", (book_id,)
    )
    conn.commit()
    print("Book returned!")


def menu():
    while True:
        print("\n===== Library Management =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Add Book")
        print("4. View Books")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            add_book()
        elif choice == "4":
            view_books()
        elif choice == "5":
            issue_book()
        elif choice == "6":
            return_book()
        elif choice == "7":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    try:
        conn = connect_db()
        cursor = conn.cursor()
        print("Connected to TiDB Cloud successfully!")
        menu()
    except (Error, RuntimeError) as error:
        print(f"Database connection error: {error}")
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()
