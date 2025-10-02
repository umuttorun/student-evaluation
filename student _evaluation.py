class studentInfo():

    def __init__(self,name,department,gpa):
        self.name = name # student's name
        self.department = department # student's department
        self.gpa = gpa 
students = [] # student information
name = input("please enter your name: ")
department = input("please choose your department: "
                   "a)medicine  " 
                    "b)engineering  " 
                    "c)administrative sciences  "
                    "d)literature  "
)
gpa = int(input("please enter your gpa: "))
students = studentInfo(name=name, department=department, gpa=gpa)
def eval(): # student evaluation
    if "a" in students.department and gpa > 2:
     print("youre good doctor " + students.name + "!")
    elif "a" in students.department and gpa ==2:
       print("youre avarege doctor " + students.name + "!")
    elif "a" in students.department and gpa < 2:
       print("youre bad doctor " + students.name + "!")

    elif "b" in students.department and gpa > 2:
     print("youre good engineer " + students.name + "!")
    elif "b" in students.department and gpa ==2:
       print("youre avarege engineer " + students.name + "!")
    elif "b" in students.department and gpa < 2:
       print("youre bad engineer " + students.name + "!")
    
    elif "c" in students.department and gpa > 2:
     print("youre good administrative scientist " + students.name + "!")
    elif "c" in students.department and gpa ==2:
       print("youre avarege administrative scientist" + students.name + "!")
    elif "c" in students.department and gpa < 2:
       print("youre bad administrative scientist " + students.name + "!")
    
    elif "d" in students.department and gpa > 2:
     print("youre good literature student " + students.name + "!")
    elif "d" in students.department and gpa ==2:
       print("youre avarege literature student" + students.name + "!")
    elif "d" in students.department and gpa < 2:
       print("youre bad literature student " + students.name + "!")   
    
eval()
end = input("enter any character to finish")

