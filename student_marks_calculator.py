


# Student Marks Calculator Using Python Functions

def get_student_name():
        name = input("Enter student name: ")
        return name
        
        
def get_marks():
        english = int(input("Enter English marks: "))
        math = int(input("Enter Math marks: "))
        science = int (input("Enter Science marks: "))
        return english , math , science

def calculate_grade(percentage):
        if percentage >= 80:
                return "A"
        elif percentage >= 70:
                return "B"
        elif  percentage >= 60:
                return "C"
        else:
                return "Fail"
        
        

student = get_student_name()
marks = get_marks()
total = sum(marks)
percentage = (total/300) * 100
grade = calculate_grade(percentage)


print("Student : " , student ) 
print("Subject marks :"  , marks)
print("Total marks: " , total)
print("Percentage: " , percentage)
print("Grade: " , grade)
