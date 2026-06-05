# 🎓 Student AI Performance Tracker

A command-line application built with Python that helps track 
student academic performance and provides personalized AI-powered 
recommendations using Groq AI (Llama 3.3).

## 💡 Why I Built This

I built this project during my summer vacation to strengthen my 
Python fundamentals and test my ability to build a real-world 
application from scratch — without following tutorials.

This project gave me deep hands-on experience with Python core 
concepts including modular programming, OOP, database integration, 
and real AI API integration.

## Features

→ Add student records:A major user entry feature encoperated to add student details like roll_no,name,subject,marks and attendance.
→ View all students:Displays all stored student records including marks and attendance per subject
→ Update marks per subject:Added feature where the student can modify the particular subject marks by through roll_no and helps to take feedback on performance in particular subject.
→ AI powered recommendations:Integrated GROQ (Llama 3.3 AI model)to suggest best practices,provide genuine feedback on student academic performance and acts like a personalized assitant..
→ SQLite database storage:Persistent local database to store and manage all student records using Python's built-in sqlite3
## Languages and tools used:
→ Python 3.11
→ SQLite3
→ Groq API (Llama 3.3)
→ python-dotenv

## Project structure:
Student_performance_tracker/
├── database.py
├── students.py
├── ai_recommender.py
├── main.py
└── .env

## ⚙️ How to Run

1. Clone the repository
   git clone https://github.com/bhargavi30-dsa/Student_Performance_Tracker_usingGROQAI

2. Install dependencies
   pip install groq python-dotenv

3. Create .env file and add your Groq API key
   GROQ_API_KEY=your_api_key_here

4. Run the application
   python main.py

## Sample Output

D:\Student_performace_tracker>python main.py
Database created
Table Created
===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.1
Enter Roll No: IT23005
Enter Name: Bhargavi Yaganti
Enter Subject: Maths
Enter Marks: 90
Enter Attendance: 89

**Data inserted successfully**

===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.1
Enter Roll No: IT2312
Enter Name: Mahi Jud
Enter Subject: Science
Enter Marks: 50
Enter Attendance: 78

**Data inserted successfully**

===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.2
Enter Roll No: IT23005

**('IT23005', 'Bhargavi Yaganti', 'Maths', 90, 89)
('IT2312', 'Mahi Jud', 'Science', 50, 78)**

===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.3
Enter Roll No: IT2312
Enter Subject: Science
Enter New Marks: 45

**Marks updated successfully**

===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.4
Enter Roll No: IT2312
API key loaded successfully
Sending request to Groq...
Response received!
It seems like Mahi Jud is facing a couple of challenges. 

Firstly, a score of 45 in Science might indicate that she's having some difficulty with the subject. To improve her score, here are a few suggestions:

1. **Seek extra help**: Encourage Mahi to talk to her Science teacher about her struggles and ask for extra guidance or tutoring. The teacher may be able to provide additional support or recommend resources to help her better understand the material.
2. **Review and practice**: Suggest that Mahi reviews her notes and textbooks regularly, and practices solving problems or past exams to reinforce her understanding of the subject.
3. **Form a study group**: Studying with classmates can be a great way to learn from one another, share notes, and stay motivated. Perhaps Mahi could join or form a study group with her peers.

Regarding her attendance, 78% is a relatively low percentage. Regular attendance is crucial for academic success, as it allows students to:

1. **Stay engaged with the material**: Being present in class helps students stay engaged with the subject matter and participate in discussions.
2. **Avoid missing important lessons**: Missing classes can lead to gaps in knowledge, making it harder to catch up later.
3. **Develop good habits**: Regular attendance helps students develop good habits, such as time management and responsibility.

To improve her attendance, you could encourage Mahi to:

1. **Create a schedule**: Help her plan out her day, week, or month to ensure she has enough time for school and other activities.
2. **Set reminders**: Suggest that she sets reminders or notifications to ensure she doesn't forget about upcoming classes or assignments.
3. **Identify and address underlying issues**: If Mahi is struggling with attendance due to personal or family issues, it may be helpful to talk to a school counselor or administrator to see if there's any support available.

By addressing both her academic and attendance challenges, Mahi can work towards improving her overall performance and achieving her goals.
===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.5

Thank you!

===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.

## 📚 What I Learned

→ Building modular Python projects with multiple interacting files
→ SQLite database design including Composite PRIMARY KEY
→ Object Oriented Programming — classes, methods, self
→ Real AI API integration using Groq (Llama 3.3)
→ Environment variables for secure API key management
→ Debugging real errors across multiple modules
→ Difference between return and print in functions
→ Python scope — how variables live inside functions
