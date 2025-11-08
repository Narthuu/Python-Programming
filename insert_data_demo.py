import sqlite3

try:
    connection = sqlite3.connect("narthana_db.db")
    cursor = connection.cursor()
    insert_data_guary = """
        INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_data = ("Narthana", "narthana@gmail.com", "MCA", "8.9")
    cursor.execute(insert_data_guary, student_data)
    connection.commit();
    print("Student Data Inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()