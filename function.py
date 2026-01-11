# """"
# hello
# world
# its
#  me saurab ghimire
# """
# print("hello world")







# #1.) python programme to calculate the sum of two numbers
# a=int(input("enter the first num:"))
# b=int(input("enter the second num:"))
# c= a + b
# print("the sum is",c)

# #2.) To find the remainder when a number is divided by z
# aj=int(input("enter the number:"))
# bj=int(input("enter the number by which u want to divide:"))
# cj=aj%bj
# print("the remiander is",cj)

# #3.) TO check the data type of the variables
# # d=float(input



# #4.) to find the average of the two numbers entered ny the users
# a=int(input("Enter the number:"))
# b=int(input("enter"))
# c=int((a+b)/2)
# print("the average of the two number is",c)


# #5.) to find the square of the number entered by the user
# a=int(input("enter the number"))
# b=a*a
# print("the square of the given number is",b)


# ##slicin



# #this is single line print statement
# print("hello world")


# #this is multi line print statement
# print("""      
#     hello
#     world its me don shaurab  """)

#  # this is the use of the module
# import pyjokes
# print(pyjokes.get_joke())

                                                    ##FUNCTION CALL AND DECLERATION#
                                                    
                                                    
                                                    
                                                    
def fun1():
  print("""
        I found a love for me
Darling, just dive right in and follow my lead
Well, I found a girl, beautiful and sweet
Oh, I never knew you were the someone waitin' for me
'Cause we were just kids when we fell in love
Not knowin' what it was
I will not give you up this time
Darling, just kiss me slow
Your heart is all I own
And in your eyes, you're holdin' mine
        
        """)
fun1() #CALLING A FUNCTION WE CAN CALL A FUNCTION MULTIPLES TIME IN A PROGRAM FROM ANY WHERE IN THE PROGRAM



name=input("enter your name:")


def greet(name,end):
  print(" Hello " +  name ,end=" ")
  print(end,end="")
  
greet(name,", How are you? ") #here the parameters name is passed in the function defined by you

#factorial of a given number using function concept
def fact():#function defination part
  product=1
  a=int(input("enter the number:"))
  for i in range(1,a+1):
    product=product*i
  print(f"the factorial of {a}! is {product}")
fact()#function calling