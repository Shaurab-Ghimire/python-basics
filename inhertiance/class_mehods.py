# class Student:
#     school = "ABC" #class attr

#     @classmethod
#     def change_school(cls, name):
#         cls.school = name

# s1 = Student()
# s2 = Student()

# Student.change_school("XYZ") # after this method is executed school becomes xyz

# print(s1.school)
# print(s2.school)



# #another one exaomple
# #__________________________________________________________________________________
# #_________________________________________________________________________________
# class Avenger:
#     team = "Avengers"

#     def __init__(self, name):
#         self.name = name

#     @classmethod
#     def change_team(cls, new_team):
#         cls.team = new_team


# # Create objects
# a1 = Avenger("Iron Man")
# a2 = Avenger("Thor")
# a3 = Avenger("Hulk")

# # Before change
# print("Before change:")
# print(a1.name, "-", a1.team)
# print(a2.name, "-", a2.team)
# print(a3.name, "-", a3.team)

# # Change team using class method
# Avenger.change_team("New Avengers")

# # After change
# print("\nAfter change:")
# print(a1.name, "-", a1.team)
# print(a2.name, "-", a2.team)
# print(a3.name, "-", a3.team)



#property decorators and getter and setter concept
# class student:
#     def __init__(self,name):
#         self.name=name
#     @property #(getter method)
#     def hello(self):
#         return self.name
#     @hello.setter #setter method
#     def hello(self,value):
#         self.name=value
# a=student("ram") #obj attr
# print(a.hello)




# class Bank:

#     def __init__(self, balance):
#         self.balance = balance


#     @property #getter
#     def check(self):
#         return self.balance


#     @check.setter #setter
#     def check(self, value):

#         self.balance = value

#         if self.balance > 10000:
#             print("You can withdraw the money")

#         else:
#             print("You can't withdraw because balance is below minimum")
# a = Bank(100004)

# print(a.check) #getter runs
# a.check = 5000 #value set so the setter runs




#opertor ovaerloading
class Student:

    def __init__(self, marks):
        self.marks = marks


    def __add__(self, other):
        return self.marks + other.marks
s1 = Student(50)
s2 = Student(60)

print(s1 + s2)

#OPERATOR OVERLOADING 

class Inventory:
    def __init__(self, slots):
        self.slots = slots  # Number of items in the inventory

    # Overloading the + operator
    def __add__(self, other): #dunder method
        # Return a new Inventory instance with the combined slots
        return Inventory(self.slots + other.slots)

    # Overloading the str() function so it prints nicely
    def __str__(self):
        return f"Inventory Bag with {self.slots} items"

# Creating two inventory objects
bag1 = Inventory(10)
bag2 = Inventory(15)

# Use the + operator!
combined_bag = bag1 + bag2

print(combined_bag)  # Output: Inventory Bag with 25 items



