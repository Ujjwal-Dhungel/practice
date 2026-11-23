# class Practice:
#     def __init__(self,name,age,sub):
#         self.name=name
#         self.age=age
#         self.sub=sub
#     def display(self):
#         print(f"Name is {self.name}")
#         print(f"Age is {self.age}")
#         print(f"Subject is {self.sub}")
# p=Practice("ujjwal",20,"Math")
# p.display()

# class Practice:
#     def setdetails(self,name,age,sub):
#         self.name=name
#         self.age=age
#         self.sub=sub
#     def displaydetails(self):
#         print(f"NAme is :{self.name}")
#         print(f"Age is :{self.age}")
#         print(f"Subject is :{self.sub}")

# p =Practice()
# p.setdetails("Ram",20,"AI")
# p.displaydetails()
#Encapsulation
# class Bank:
#     def __init__(self):
#         self.__balance=5000#private
#         self._setbalance=4000#protected
#         self.settbalance=1000#public

#     def show_balance(self):
#         print(self.__balance)
#     def pratectedbalance(self):
#         print(self._setbalance)
#     def publicbalance(self):
#         print(self.settbalance)

# b=Bank()
# b.show_balance()
# b.pratectedbalance()
# b.publicbalance()

#inheritance
class Parent:
    def show(self):
        print("I am a parent")

class Child(Parent):
    pass
class newchild(Parent):
    pass
class anewchild(Child):
    pass
c=anewchild()
c.show()

#polymorphism
class Dog:
    def sound(self):
        print("Bark")
class Cat:
    def sound(self):
        print("Meow")
d=Dog()
c=Cat()
d.sound()
c.sound()

#abstraction
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Bark")

d=Dog()
d.sound()