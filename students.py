#creating student class
class Student:
    def __init__(self, roll_no, name, subject, marks, attendance):
        self.roll_no=roll_no
        self.name=name
        self.subject=subject
        self.marks=marks
        self.attendance=attendance
       
      
#creating get details function to display the student details
    def get_details(self):
      return f"Roll_no: {self.roll_no} | Name: {self.name} | Subject: {self.subject} | marks: {self.marks} | attendance: {self.attendance}"
    
#creating method for low student performer
    def is_low_performer(self):
      if self.marks<60:
        return "The Student Performance is not good"
      else:
        return "You\'re improving"
        
#updating marks method
    def update_marks(self,updated_subject,new_marks):
     self.marks=new_marks
     self.subject=updated_subject
     return f"Marks of {updated_subject} is updated successfully"          
