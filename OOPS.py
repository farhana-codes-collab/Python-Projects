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


#  Q1 OOPs Practice questions with Class Method

class School:
   total_students = 100 #without constructor

   @classmethod
   def display(cls):
      return cls.total_students

print (School.display())


#Q2 
class School:
    def __init__(self, name, age): # with constructor
      self.name = name
      self.age = age
    @classmethod
    def welcome(cls):
       return "welcome to School"

school1 = School("Ali" , 20)

print(school1.name)
print(school1.age)
print(school1.welcome())





# OOPS practice questions with static method

class Calculator:
    @staticmethod
    def add(a , b):
        return a+b
print(Calculator.add(10,20))

# Q2
class Marks:
    @staticmethod
    def percentage(a , b):
        return a/b *100
print(Marks.percentage(80,100))

   
      