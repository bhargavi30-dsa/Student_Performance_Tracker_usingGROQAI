from database import create_connection, create_table, insert_values, fetch_details, update_marks,get_student_by_roll_no
from ai_recommender import get_recommendation
from students import Student

conn=create_connection()
create_table(conn)

#menu using string methods
def show_details():
    print("===== Student Performance Tracker =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Update Marks")
    print("4. Get AI Recommendation")
    print("5. Exit")
    print("========================================")
    
#looping through methods to perform operations
while True:
    show_details()
    choice=input("What operation you want to perform,choose it.")
    if choice=="1":
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        subject = input("Enter Subject: ")
        marks = int(input("Enter Marks: "))
        attendance = int(input("Enter Attendance: "))
        insert_values(conn, roll_no, name, subject, marks, attendance)
    elif choice=="2":
        roll_no = input("Enter Roll No: ")
        rows = fetch_details(conn)
    elif choice=="3":
        roll_no = input("Enter Roll No: ")
        subject = input("Enter Subject: ")
        new_marks = int(input("Enter New Marks: "))
        update_marks(conn, roll_no, subject, new_marks)
    elif choice=="4":
        roll_no = input("Enter Roll No: ")
        student_data = get_student_by_roll_no(conn, roll_no)
        student = Student(
            student_data[0],
            student_data[1],
            student_data[2],
            student_data[3],
            student_data[4]
        )
        recommendation = get_recommendation(
            student.roll_no,
            student.name,
            student.marks,
            student.subject,
            student.attendance
)
        print(recommendation)
    elif choice=="5":
        print("Thank you!")     
    else:
        print("Invalid Choice")  
                     

