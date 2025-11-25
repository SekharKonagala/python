# 1.Create a base class Animal that has a method sound. Extend this class with subclasses Dog and Cat where both provide their specific implementations for the sound they make 
# Base class
'''class Animal:
    def sound(self):
        print("Some normal animal sound")
# sub class dog
class Dog(Animal):
    def sound(self):
        print("woof woof")
# sub class cat
class Cat(Animal):
    def sound(self):
        print("meow meow")
    
a=Animal()
d=Dog()
c=Cat()
a.sound()
d.sound()
c.sound()'''


# 2.Develop a base class Vehicle with a method type_of_vehicle. Extend this class with subclasses Bike and Car, and provide specific types for each vehicle. 
# Base class
'''class Vehicle:
    def type(self):
        return "Unknown Vehicle"

# Subclass for Bike
class Bike(Vehicle):
    def type(self):
        return "This is a two-wheeler bike."

# Subclass for Car
class Car(Vehicle):
    def type(self):
        return "This is a four-wheeler car."

# Testing the classes
v = Vehicle()
b = Bike()
c = Car()

print(v.type())  
print(b.type())
print(c.type())  '''

# 3.Design a base class Fruit with an attribute taste. Extend this class with subclasses Apple and Orange, setting their specific taste in their constructors. 

'''class Fruits:
    def __init__(self,taste):
        self.taste=taste
    def show_taste(self):
        print(f"Taste:{self.taste}")
class Apple(Fruits):
    def __init__(self):
        super().__init__("Sweet")
class Orange(Fruits):
    def __init__(self):
        super().__init__("Sweet or Sour")
f=Fruits("Fruits taste")
a=Apple()
o=Orange()
f.show_taste()
a.show_taste()
o.show_taste()'''


# Normal
'''class Fruits:
    def taste(self):
        print("Taste of the fruits")
class Apple(Fruits):
    def taste(self):
        print("It is a sweet")
class Orange(Fruits):
    def taste(self):
        print("sweet or sour")
f=Fruits()
a=Apple()
o=Orange()
f.taste()
a.taste()
o.taste()'''



'''
class Bank:
    def __init__(self,p,t,r):
        self.principle=p
        self.tenure=t
        self.roi=r
    def simpleint(self):
        return(self.principle*self.tenure*self.roi)/100
    @classmethod
    def generateobj(cls,info):
        p,t,r=info.split('|')
        obj=cls(int(p),int(t),int(r))
        return obj



class NewBank(Bank):
    def compoundint(self):
        amt=(1+self.principle)*self.tenure*(self.roi/100)
        return amt


obj=NewBank.generateobj('100000|12|10')
amount=obj.simpleint()
print('Amount including intrest is',amount)
amount=obj.compoundint()
print('Amount including intrest is',amount)'''











