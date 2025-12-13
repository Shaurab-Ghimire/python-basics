
# # print("hello world this is me saurab ghmimire")
# # print("congratulations")
# # hellooo world 
# # print("hello world its me saurab ghimire")
# # # write a python programme to calculate the area of the right angled triangle by asking the users about the length of the two sides
# # a=int(input("enter the length of one sides"))
# # b=int(input("enter the length of the remainig sides"))
# # c=1/2 * a * b
# # print("The area of the triangle is",c)
# print("Hello its me saurab ghimire and i live in itahari two aanpgachhi and i have completed my 12 from sushma godawari secondary school then after that i have prepared for the entrance of the engineering courses and gotadmitted in the computer science in the first attemp")
# print('''Twinkle, twinkle, little star
# How I wonder what you are
# Up above the world so high
# Like a diamond in the sky
# Twinkle, twinkle, little star
# How I wonder what you are
# Twinkle, twinkle, little star
# How I wonder what you are
# Up above the world so high
# Like a diamond in the sky
# Twinkle, twinkle, little star
# How I wonder what you are''')
# import pyttsx3
# engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

# engine.say("""swastika is guuuuuuuuooooo  """)
# engine.runAndWait()

# x=int(input("enter the first number:"))
# # y=int(input("enter the second number:"))
# if(x>y):
#     {
#         print("The greatest number is",x)
#     }
# else:{
#     print("the greatest number is",y)
# }

# a=int(input("Enter the first number:"))
# b=int(input("Enter the second number:"))
# if(a %2 == 0 & b%2==0):
#     {
#         print("The given numbers are even")
#     }
# else:
#     {
#         print("The given numbers are odd")
#     }
#     print("hello world")
import math
a=int(input("enter the number"))
b=int(input("enter the numbber:"))
c=int(input("enter the number:"))
if (a+b>c)&(b+c>a)&(c+a>b):
   s=(a+b+c)/2
   A=math.sqrt(s*(s-a)*(s-b)*(s-c))
   print("the area is",A)


else:
     print("The given number doesnt form a triangle")   
    