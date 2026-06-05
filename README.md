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
Data inserted successfully
===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.1
Enter Roll No: IT2312
Enter Name: Mahi Yahi
Enter Subject: Science
Enter Marks: 56
Enter Attendance: 78
Data inserted successfully
===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.2
('IT23005', 'Bhargavi Yaganti', 'Maths', 90, 89)
('IT2312', 'Mahi Yahi', 'Science', 56, 78)
Roll_no: IT23005 | Name: Bhargavi Yaganti | Subject: Maths | marks: 90 | attendance: 89
Roll_no: IT2312 | Name: Mahi Yahi | Subject: Science | marks: 56 | attendance: 78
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
Enter New Marks: 50
Marks updated successfully
After Modification:
Roll_no: IT2312 | Name: Mahi Yahi | Subject: Science | marks: 50 | attendance: 78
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
It seems like Mahi Yahi is facing a bit of a challenge. Scoring 50 in Science suggests she may be struggling with the subject, and 78% attendance is relatively low.

To improve, I would suggest the following:

1. **Attend classes regularly**: Mahi should aim to attend classes every day to catch up on any missed material and participate in discussions.
2. **Seek help from the teacher**: She should talk to her Science teacher about her struggles and ask for extra help or guidance. The teacher may be able to provide additional resources or one-on-one support.
3. **Practice and review regularly**: Mahi should set aside dedicated time each day to review her Science notes, practice problems, and past exams. Consistency is key to improving understanding and retaining information.
4. **Identify areas of difficulty**: She should try to identify specific topics or concepts in Science that she's struggling with and focus her efforts on improving those areas.
5. **Consider tutoring or study groups**: If Mahi is still struggling, she may want to consider seeking help from a tutor or joining a study group to get additional support and motivation.

It's also important to note that improvement takes time and effort. Mahi should be patient, stay positive, and celebrate small victories along the way.

What do you think? Is there anything specific you'd like to add or any concerns you have about Mahi's situation?

===== Student Performance Tracker =====
1. Add Student
2. View All Students
3. Update Marks
4. Get AI Recommendation
5. Exit
========================================
What operation you want to perform,choose it.5
Thank you!

## 📚 What I Learned

→ Building modular Python projects with multiple interacting files
→ SQLite database design including Composite PRIMARY KEY
→ Object Oriented Programming — classes, methods, self
→ Real AI API integration using Groq (Llama 3.3)
→ Environment variables for secure API key management
→ Debugging real errors across multiple modules
→ Difference between return and print in functions
→ Python scope — how variables live inside functions
