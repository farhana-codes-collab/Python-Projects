


# Student Directory Using Python Functions

def get_student_name():
        name = input("Enter student name: ")
        return name
        
        
def get_marks():
        english = int(input("Enter English marks: "))
        math = int(input("Enter Math marks: "))
        science = int (input("Enter Science marks: "))
        return english , math , science


def get_age():       
        age = int(input("Enter your age: "))
        return age

def get_gender():
        gender = input("Enter your gender: ")
        return gender
       


student = get_student_name()
marks = get_marks()
age = get_age()
gender = get_gender()


print("student : " , student ) 
print("marks :"  , marks)
print("age :" , age)
print("gender:" , gender)