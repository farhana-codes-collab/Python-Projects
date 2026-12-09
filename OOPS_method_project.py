# Student Management System by using OOPs all 3 Methods

class Student:
    school = "Bright Future School" 
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance Method
    def show_student(self):
        print("Name:" , self.name)
        print("Marks:" , self.marks)

    # Class Method
    @classmethod
    def change_school(cls , new_school):
        cls.school = new_school

    # Static Method
    @staticmethod
    def percentage(marks,total):
        return(marks/total)*100


# create object
student1 = Student("Ali", 80)

# Call Instance method
student1.show_student()

# Call Class method
student1.change_school("Knowledge School")

# Call Static method
result = Student.percentage(80,100)

print("New school:" , Student.school)
print("percentage:" , result)