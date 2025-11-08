import sqlite3

try:
    connection = sqlite3.connect("narthana_db.db")
    cursor = connection.cursor()
    insert_data_guary = """
        INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_records = [
        ("Kiran", "kiran@gmail.com", "ECE", 7.8),
        ("Chitra", "chitra@gmail.com", "AIML", 6.9),
        ("Prakash", "prakash@gmail.com", "AIDS", 7.2),
        ("Kavi", "kavi@gmail.com", "MECH", 8.8)
        ]
    cursor.executemany(insert_data_guary, student_records)
    connection.commit()
    print("All Student Records Inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()