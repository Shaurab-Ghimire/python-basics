# object oriented programming conpect practice set


# 1.create a class to store the information of the employee working on the microsoft

# class employee:
#     company="microsoft"
#     def __init__(self,name,salary,position):
#         self.name=name
#         self.salary=salary
#         self.position=position
        
#     def welcome(self):
#         print("welcome,",self.name)
# ob1=employee("Shaurab",10000,"Developer") 
# print(ob1.name,ob1.position,ob1.salary,ob1.company)
# ob1.welcome()


#2.create a program to store the records of the students of the sushma godawari college
# class Sushma:
#     college_name="Sushma Godawari" #class attr
#     def __init__(self,name,address,contact_info):
#         self.name=name
#         self.address=address
#         self.contact_info=contact_info
#     def welcome(self):
#         print("Welcome to Sushma Godawari ,",self.name)
        
# a=Sushma("Jamsed","Belbari",9806453145)
# print(a.name,a.address,a.college_name,a.contact_info)
# a.welcome()
# b=Sushma("Shusil","Itahari",9842584301)
# print(b.name,b.address,b.college_name,b.contact_info)
# b.welcome()

#write a class calcultor capable of finding the square root ,square and cube if a number
# class calculator:
#     def __init__(self,n):
#         self.n = n
#     def square(self):
#      print(f"The square of the given number is {self.n*self.n}")
#     def cube(self):
#         print(f"The cube of the given number is {self.n*self.n*self.n}")
        
#     def square_root(self):
#         print(f"The square root of the given number is {self.n**1/2}")  
# a=calculator(8)
# a.square()
# a.cube()
# a.square_root()



#4.checking the priority of the object instance and class attr

# class school:
#     a=1000 #class attr

# b=school()
# print(b.a)#prints class attributes because the obj attr is not present
# b.a=0 #obj attr is set
# print(b.a) #resul= 0 obj attr >  class attr prints the obj attr beacause the obj attr is present

# print(school.a) #print the class attrubute




#5.create a program with the use of the static method

# class avengers:
#     def __init__(self,name,weapon):
#         self.name=name
#         self.weapon=weapon
#     @staticmethod #it is used when we don't pass the argument to the function
#     def greet():
#         print("hello iron-man how are you!!!!")
        
# a=avengers("iron man","Jarvis")
# print(a.name,a.weapon)
# a.greet()
    
    
#6.write a class train which has methods to book a ticket,get status (no of seats )  and get fare infromation of the train running under nepali railways

# import random

# class train:
#     def ticket(self,trainno,frm,to):
#         print(f"Your ticket has been booked in tain no {trainno} from {frm} to {to}")
#     def status(self,trainno):
#             print(f"your train number is {trainno}")
#             print("Your tain is successfully heading towars your location")
#     def infromation(self,trainno,frm,to):
#         print(f" Your tain number is {trainno}")
#         print(f"Train is heading from {frm} to {to}")
#         print(f"The cost of the ticket of the train from{frm} to {to } is {random.randint(400,1000)}")
        
# shaurab=train()
# shaurab.ticket(23,"Itahari","Ktm")
# shaurab.status(23)
# shaurab.infromation(23,"Itahari","Ktm")

class harry:
    def __init__(slf,name,hello):
        slf.name=name
        slf.hello=hello
a=harry("ram",1)
print(a.name,a.hello)
 
#self can be replaced by the any name it does't change anything
