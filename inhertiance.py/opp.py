# """object oriented programming apporach to solve the problem using the object which increase the reusability of the code"""
# """two major block:
#      object and class
#       class:blueprint or the templete
#       ex. aplication form is considered to be a class
#       when a student fill the form by entering the valid data the form is called as student aplicvation form (object)
     
     
#      """
     
# class election():
#     primeminister="Balen Shah"  # class attribute means belong to the class direcctly not to the particular object
#     financeminister="Dr. Swornim Wagle"
#     homeminister="Rabi Lamichanne"
    
# nepal=election() #here nepal is an object 
# print(nepal.primeminister)



# """In Python, a class is like a blueprint, and an object is an instance created from that blueprint.

# To access the variables (attributes) and functions (methods) inside a class, we usually create an object of that class.

# instance attribute(object attribute) take preferences over class attribute during the assignment and the retrival

# """
# class Student:
#     name = "Shaurav"

#     def greet(self):
#         print("Hello")

# # creating object
# s1 = Student()
# s1.cast="Ghimire"# this is object(instance) attribute { belong to the particular object}

# # accessing class variable
# print(s1.name,s1.cast)

# # accessing class method
# s1.greet()


# """priority order of the class attribute and instance attribute"""
# class Student:
#     name = "Shaurav"#class attribute

#     def greet(self):#class method (function)    here self is an prameter self refer to the instance of the class means when we use the self parameter object is passed into the function as an attribute
#         print("Hello")

# # creating object
# s1 = Student()

# s1.cast="Ghimire"# this is object(instance) attribute { belong to the particular object}
# s1.name="Nirmala"


# "here we have two name attribute one belongs to class and other belong to object so while printing the name object attribute will get more priority "


# # accessing class variable
# print(s1.name,s1.cast)

# # # accessing class method
# # s1.greet()#equivalent to student.greet(s1)
# class patak:
#     name="sadhana"
#     language="nepali"
#     def pagal(self):
#         print(f" the language is {self.language}.")
        
#     def greet(self):
#         print(f"{self.name} ,hello. How are you?")
        
        
        
        
#         """ 
#         if we use the methods/function inside the class then we need to use the self as an argument fo the function
        
#         """
        
        
# # harry=patak()
# # harry.language="hindi"
# # # harry.pagal()
# # "alterntive"
# # patak.pagal(harry)
# # harry.greet()
 # "satic method"
# """
#     we  use the @staticmethod inside the class because sometimes the fucntion dont need any argument to run so if we dont use the self inside the agument it will display an error but if we use the word @staticmethod we don't need to ise the self inside the function argument
            
#                
                        
# class tour:
#     name="Shaurab Ghimire"
#     location="manang & mustang"
#     budget="almost about 30k"
#     def treaking(self):
#         print(f"{self.name} is planniong to visit {self.location} with an approximate budget of {self.budget}")
        
#     @staticmethod
#     def greet():
#              print("hello how are you")         
# holiday=tour()
# holiday.treaking()
# holiday.greet()



         
         
         
#         #  vvi important topic
            
# " _init_() or can be called as an constructor "
# """"
# it is one example of the dunder effect which is automaticaaly called
#  which starts with underscore
#  __init__ is a special method, and for it to work:

# It must be inside a class
# It must be defined as a function (method)

# also it is called when whenever we create any object
# # """
# # class tour:
# #     name="Shaurab Ghimire"
    
# #     def __init__(self):
# #      print("hello world")

# # harry=tour()
# # print(f"{harry.name}")



# #crating a record book of the students
# class Student:
#     #default constructor
#     def __init__(self):
#         pass
    
    
    
#     #parameterized constructor
#     def __init__(self,name,marks,faculty):
#         self.name=name
#         self.marks=marks
#         self.faculty=faculty
#         print("adding the students detalis to the database")
        
        
        
        
# s1= Student("Ram",94.4,"BCT")
# print(s1.name,s1.marks,s1.faculty)


# s2= Student("Hari",96.4,"civil")
# print(s2.name,s2.marks,s2.faculty)


class sushma:
    college="Sushma Godawari " #common to all the students
    name="anonymous"#class attr
    def __init__(self,name,address):
        self.name=name #obj attr > class attr
        self.address=address
    def hello(self):
        print("Welcome", self.name)
 
s1=sushma("Ram","Itahari")
s1.hello()
print(s1.name,s1.address,s1.college)
s2=sushma("Hari","Aanpgachhi")
s2.hello()
print(s2.name,s2.address,s2.college)
     