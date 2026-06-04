import sqlite3
#it creates a door to open a database,opens a database file
def create_connection():
    #connecting database 
    conn=sqlite3.connect("student.db")
    #creating cursor object to perform CRUD operations
    cursor=conn.cursor()
    print("Database created")
    #note-A variable created inside the function lives and dies-unless it returns,without returning the function still executed but we can never see the results-the result will be trapped inside,it wont be displayed on the screen and we cant use,pass it anywhere
    return conn
#creating table
def create_table(conn):
    cursor=conn.cursor()
    #executes in memory temporarily
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(               
    roll_no TEXT,
    name TEXT,
    subject TEXT,
    marks INTEGER,
    attendance INTEGER,
    PRIMARY KEY(roll_no,subject)
    )      
""")
    #saves the work(changes/results) permanently to database
    conn.commit()
    print("Table Created")

#inserting values
def insert_values(conn,roll_no,name,subject,marks,attendance):
    cursor=conn.cursor()
    #executes in memory temporarily
    cursor.execute("INSERT INTO students VALUES (?,?,?,?,?)", (roll_no,name,subject,marks,attendance))
    conn.commit()
    print("Data inserted successfully")

#Fetching the details
def fetch_details(conn):
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM students") 
    rows = cursor.fetchall() 
    for i in rows:
        print(i)
    return rows   
#updating the marks
def update_marks(conn,roll_no,subject,new_marks):
    cursor=conn.cursor()
    cursor.execute("UPDATE students SET marks=? WHERE subject=? AND roll_no=? ", (new_marks, subject, roll_no)) 
    conn.commit()
    print("Marks updated successfully")
    
def get_student_by_roll_no(conn,roll_no):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",(roll_no,)
    )
    return cursor.fetchone()  
