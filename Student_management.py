from db_stu_management import create_db_connection


# Create student table
def create_student_table():

    conn = create_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_master (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT,
            age INTEGER
        )
    """)

    conn.commit()
    conn.close()

    print("Student table created successfully!")



# 2. Add a new student (CREATE)
def add_student():

    name = input("Enter student name: ")
    address = input("Enter student address: ")
    age = int(input("Enter student age: "))

    conn = create_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO student_master (name, address, age)
        VALUES (?, ?, ?)
    """, (name, address, age))

    conn.commit()
    conn.close()

    print("Student added successfully!")


# 3. View all students (READ)
def view_students():

    conn = create_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student_master")

    students = cursor.fetchall()

    conn.close()

    if students:
        print("\n----- Student Details -----")

        for student in students:
            print("ID:", student[0])
            print("Name:", student[1])
            print("Address:", student[2])
            print("Age:", student[3])
            print("---------------------------")
    else:
        print("No students found!")


# 4. Search student by ID (READ)
def search_student():

    student_id = int(input("Enter student ID: "))

    conn = create_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM student_master WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    conn.close()

    if student:
        print("\nStudent found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Address:", student[2])
        print("Age:", student[3])
    else:
        print("Student not found!")


# 5. Update student details (UPDATE)
def update_student():

    student_id = int(input("Enter student ID to update: "))

    name = input("Enter new name: ")
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    conn = create_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE student_master
        SET name = ?, address = ?, age = ?
        WHERE id = ?
    """, (name, address, age, student_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")

    conn.close()


# 6. Delete student (DELETE)
def delete_student():

    student_id = int(input("Enter student ID to delete: "))

    conn = create_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM student_master WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

    conn.close()


# 7. Main menu
def main():

    create_student_table()

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()

