import sqlite3

# 1. Database Connection & Table Creation
def connect_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            marks REAL
        )
    """)
    conn.commit()
    return conn

# 2. Add New Student (Create)
def add_student(conn):
    try:
        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Student Name: ")
        course = input("Enter Course (e.g., MCA, BCA): ")
        marks = float(input("Enter Marks (%): "))
        
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (roll_no, name, course, marks) VALUES (?, ?, ?, ?)",
                       (roll_no, name, course, marks))
        conn.commit()
        print("Student added successfully!")
    except sqlite3.IntegrityError:
        print("Error: Roll Number already exists!")
    except ValueError:
        print("Error: Invalid input! Roll No and Marks must be numbers.")

# 3. View All Students (Read)
def view_students(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    
    print("\n--- ALL STUDENTS ---")
    if not rows:
        print("No records found.")
    else:
        print(f"{'Roll No':<10} {'Name':<20} {'Course':<12} {'Marks':<8}")
        print("-" * 52)
        for row in rows:
            print(f"{row[0]:<10} {row[1]:<20} {row[2]:<12} {row[3]:<8}")

# 4. Search Student by Roll No
def search_student(conn):
    roll_no = int(input("Enter Roll Number to search: "))
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,))
    row = cursor.fetchone()
    
    if row:
        print(f"\nFound -> Roll No: {row[0]} | Name: {row[1]} | Course: {row[2]} | Marks: {row[3]}%")
    else:
        print("Student not found.")

# 5. Update Student Marks (Update)
def update_marks(conn):
    roll_no = int(input("Enter Roll Number to update marks: "))
    new_marks = float(input("Enter New Marks (%): "))
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET marks = ? WHERE roll_no = ?", (new_marks, roll_no))
    conn.commit()
    
    if cursor.rowcount > 0:
        print("Marks updated successfully!")
    else:
        print("Student not found.")

# 6. Delete Student (Delete)
def delete_student(conn):
    roll_no = int(input("Enter Roll Number to delete: "))
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
    conn.commit()
    
    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")

# 7. Main Menu Loop
def main():
    conn = connect_db()
    while True:
        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_student(conn)
        elif choice == '2':
            view_students(conn)
        elif choice == '3':
            search_student(conn)
        elif choice == '4':
            update_marks(conn)
        elif choice == '5':
            delete_student(conn)
        elif choice == '6':
            print("Closing database and exiting...")
            conn.close()
            break
        else:
            print("Invalid choice! Please select 1-6.")

if __name__ == "__main__":
    main()