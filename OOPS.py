# OOPS Practice with Instance/Object Method
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


    def display(self):
      return self.name, self.age
    
student1 = Student("Ali", 20)
student2 = Student("Rose" , 22)

print(student1.display())
print(student2.display())




class School:

    def __init__(self,sections, rooms):
      self.sections = sections
      self.rooms = rooms


    def  display(self):
      return self.sections , self.rooms

class1 = School(20 , 10)
class2 = School(10 , 10)

print(class1.display())
print(class2.display()) 