from database import create_connection, create_table, insert_values, fetch_details, update_marks,get_student_by_roll_no
from ai_recommender import get_recommendation
from students import Student

conn=create_connection()
create_table(conn)

#menu 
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
        student=Student(roll_no,name,subject,marks,attendance)
        #passing the variables to database through class
        insert_values(conn, student.roll_no, student.name, student.subject,student.marks, student.attendance)
    elif choice=="2":
        rows = fetch_details(conn)
        for row in rows:
            student=Student(row[0],row[1],row[2],row[3],row[4])
            print(student.get_details())
    elif choice=="3":
        roll_no = input("Enter Roll No: ")
        subject = input("Enter Subject: ")
        new_marks = int(input("Enter New Marks: "))
        fetch_student=get_student_by_roll_no(conn,roll_no)
        student=Student(
            fetch_student[0],
            fetch_student[1],
            fetch_student[2],
            fetch_student[3],
            fetch_student[4]
        )
        #calling update marks function of class
        student.update_marks(subject,new_marks)
        #saving the updated version by calling update marks function of database
        update_marks(conn, roll_no, subject,new_marks)
        print("After Modification:")
        #calling get_details function of class,details will be displayed using temporary working memory which is object in this case and the data kills if the program stops
        print(student.get_details())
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
        break   
    else:
        print("Invalid Choice")  
                     

