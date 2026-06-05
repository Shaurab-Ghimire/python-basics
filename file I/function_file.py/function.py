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

##                          FUNCTION CALL AND DECLERATION#
                                                                                      
# def fun1():
#   print("""
#         I found a love for me
# Darling, just dive right in and follow my lead
# Well, I found a girl, beautiful and sweet
# Oh, I never knew you were the someone waitin' for me
# 'Cause we were just kids when we fell in love
# Not knowin' what it was
# I will not give you up this time
# Darling, just kiss me slow
# Your heart is all I own
# And in your eyes, you're holdin' mine
        
#         """)
# fun1() #CALLING A FUNCTION WE CAN CALL A FUNCTION MULTIPLES TIME IN A PROGRAM FROM ANY WHERE IN THE PROGRAM



# name=input("enter your name:")


# def greet(name,end):
#     print(" Hello " +  name ,end=" ")
#     print(end,end="")
#     return "\nok fine"
  
# a=greet(name,", How are you? ") #here the parameters name is passed in the function defined by you
# print(a)


# # return type function
# """ function which retuns the value after exceuting the code and return the value obtained to the block where the function has been called"""
# #factorial of a given number using function concept
# def fact():#function defination part
#   product=1
#   a=int(input("enter the number:"))
#   for i in range(1,a+1):
#     product=product*i
#   return(product)


# n=fact()#function calling
# print(f"the factorial of thr given number is {n}")

"""here we have assign a defult parameter which is {end="THANKYOU???"} in this case which function is to add that parameter by defult when not any arguments is passed while calling upon the function"""



# def hero(name="james",end="thankyou!!!"):
#   print(f"Good Day {name} \n {end}")


# hero("shaurab") #we have passed only one arguments while calling up a function here the arguments for parameter end is not passed by the user so the default value is assigned
  

#recursion = caliing a function in itself


"""
  calling a function in it self 
  one basic example if : calculation of factorial
  faxctorial(1)=1
  faxctorial(2)=2x1
  faxctorial(3)=3x2x1
  faxctorial(4)=4x3x2x1
  faxctorial(5)=5x4x3x2x1
  ....
  factorial(n)=n x (n-1) x (n-2) x...........3 x 2 x 1
  factroial(n)=n x factorial(n-1) this process continues till it reaches one.
  suppose u entered 5.
  factorial(5)=5xfactorial(4)
              =5x4xfactorial(3)
              =5x4x3xfactorial(2)
  here factorial(),is a function which is used in itself
  
  
#   """
# def fact(n):

#   if n==0 or n==1:
#     return(1)
#   else:
#     return(n*fact(n-1))
  
  
  
  
# n=int(input('enter the number:'))
# a=fact(n) #call function now it goes to the function defination block  with an argument and then the block of the code is executed and it return the value to the place where the function is trigged
# print(f"The factorial of the {n}! number is {a}")

# #practice set of function and recursion


# #    1.) use functions and find the greatest of three numbers

# def greatest(a,b,c):
#   if a>b and a>c:
#     return a,"the greatest"
#   elif b>a and b>c:
#     return b,"the greatest"
#   else:
#     return c,"the greatest"
  
# a=int(input("enter the number:"))
# b=int(input("enter the number:"))
# c=int(input("enter the number:"))
# g=greatest(a,b,c)
# print(f"{g}")
  
# #2.) celsis to fahrenheit degree

# def temp(deg):
#   fah=(9/5*deg)+32
#   return fah
# deg=int(input("enter the temperature in degree celsius:"))
# print(f"The temp in fahrenheit scale is {temp(deg)}")


# #3. use of function to find the sum of n natural numbers
# def sum(n):
#   add=0
#   for i in range (1,n+1):
#      add=add+i
#   return(add)
# n=int(input("Enter the number:"))
# print(f"The sum of the first {n} natural number is {sum(n)}")


# #using recursion find the sum of first n natural numbers
# def sum(n):
#   if n==0:
#     return 0
#   else:
#     return n+sum(n-1)

# n=int(input("Enter the number:"))
# print(f"The sum of the first {n} natural number is {sum(n)}")

# #4.to print the decreassing nature of star using function
# def pattern(n):
#   for i in range(n):
#     for j in range (i,n):
#       print("*",end=" ")
#     print()
#   return
# n=int(input("Enter the number:"))
# pattern(n)



# #5. how to stop the python print() function to print a new line
# """ in pyhton programming the print() function automaticaly add the new line after executing what's written inside it.
#   To stop this we use end functionality . here the use of the end functionality prints the given statements in the new line
#   """
  
# print("hello \t",end="")
# print("hello \t",end="")
# print("hello \t",end="")
# print("hello \t",end="")


#6. to convet the inches to centimeter using the function concpt
# """1 inch = 2.54 centimeter"""
# def conversion(inches):
#   cm=inches * 2.54
#   return(cm)
# inches=int(input("Enter the length in inches:"))
# print(f"The respective values of the inches in centimeter is {conversion(inches)}")

# #7. multiplication table of the given number
# def table(n):
#   for i in range(1,11):
#     print(f"{n}x{i}={n*i}")
# n=int(input("Enter the number:")) 
# table(n)


# #8.to remove the given word form a list using function and strip the word at the same time
# def remove(l,word):
#   n=[]
#   for item in l:
#     if not(item==word):
#       n.append(item.strip(word))
#   return(n)
# word=input("Enter the word which u want to strip:")
# l=["harry","shyam","moham"]
# a= remove(l,word)
# print(f"{remove(l,word)}")


## rock paper scissor game 
"""1 for rock 
2 for sciisor 
and 3 for paper"""

import random

computer = random.choice([1,2,3])
# your_choice = input("Enter your choice between r ,p and s: ")
your_choice = input("\n🎮 Choose your move (r = ✊ | p = 🖐️ | s = ✌️): ")


games = {"r":1, "p":3, "s":2}
revgame = {1:"Rock ✊", 2:"Scissors ✌️", 3:"Paper 🖐️"}

ur_choice = games[your_choice]

print(f"\n🧑 Your choice was {revgame[ur_choice]}")
print(f"💻 Computer choice was {revgame[computer]}\n")

if ur_choice == computer:
    print("🤝 DRAW!!! 😐")
else:
    if(computer==1 and ur_choice==2):
        print("😞 You Lost! 💔")
    elif(computer==1 and ur_choice==3):
        print("🎉 You Won! 🏆🔥")
    elif(computer==2 and ur_choice==3):
        print("😞 You Lost! 💔")
    elif(computer==2 and ur_choice==1):
        print("🎉 You Won! 🏆🔥")
    elif(computer==3 and ur_choice==1):
        print("😞 You Lost! 💔")
    elif(computer==3 and ur_choice==2):
        print("🎉 You Won! 🏆🔥")
    else:
        print("⚠️ Error occurred 😵‍💫")
#same program but using some logic to make it short
    """
    claculate the (computer-ur_choice) if this gives -1 or 2 we lose but if (computer-yr_chhoice) gives -2 or 1 we won
    
    
    
    """
# else:
#     if((computer-ur_choice)==1 or (computer-ur_choice)== -2):
#         print("🎉 You Won! 🏆🔥")
#     elif((computer-ur_choice)== 2 or (computer-ur_choice)== -1):
#         print("😞 You Lost! 💔")
#     else:
#         print("⚠️ Error occurred 😵‍💫")
        