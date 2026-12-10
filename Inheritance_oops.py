# OOPs Inheritance Project: Vehicle management System
class Vehicle:
    def __init__(self,brand, speed):
          self.brand =  brand
          self.speed = speed
    def show_info(self):
         print("Brand:" , self.brand)
         print("Speed:" , self.speed)

class Truck(Vehicle):
   # pass # pass because same as parent class vehicle.no need to change.
   def show_info(self):
        print("Truck Brand:" , self.brand)
        print("Truck Speed:" , self.speed)
          

class Bike(Vehicle):
    def __init__(self, brand, speed , color):
          super().__init__(brand, speed )
          self.color = color
    def show_color(self):
         print("Bike Color:" , self.color)

    def show_info(self):
         print("Bike Brand:" , self.brand)
         print("Bike speed:" , self.speed)

truck1 = Truck("Toyota" , 300)
bike1 = Bike("Honda" , 300 , "Blue")


truck1.show_info()

bike1.show_info()
bike1.show_color()