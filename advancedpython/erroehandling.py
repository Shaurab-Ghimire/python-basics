# try:
#     num = int(input("Enter a number: "))
#     result = 100 / num

# except Exception as a:
#     print("An error occurred:", a)

# # except ValueError:
# #     print("Invalid input")0

# # except ZeroDivisionError:
# #     print("Cannot divide by zero")

# else:
#     print("Result is:", result)

# finally:
#     print("Program ended")
# #------------------------------------------------------------------------
# #------------------------------------------------------------------------
# try:#in this block the statements which can possibly throw an error is written
#     a = int(input("enter a number:"))
#     print(a)

# # except ValueError: #it handles the error thrown by the try block
# #     print("Error occured"

# # alternative of execpt case if we do'n't know the error type
# except Exception as e:#handles the error thrown
#     print("unknown error occured:", e)

# else:#it runs only if the try bolck is successfuly completed
#     print("no error occured")

# finally:
#     print("program execution completed successfuly")

#-------------------------------------------------------------------

"""use case of the exception raise in python programming"""
# a = int(input("enter any number:"))
# b = int(input("enter any number:"))
# if b == 0:#the program gets terminated when the value of b is zero
#     raise ZeroDivisionError("number can't be divided by zero please enter another number")
# else:
#     print(f"the division of a/b is : {a/b}")


# def check_age(age):
#     if age < 18:
#         raise ValueError("You must be 18 or above")
#     return "Allowed"


# print(check_age(16))


# def createbankingacc(age): #base case age>18 
#     if age<18:#true condition throws and error
#         raise ValueError("You are not elligible to crate a banking acc...")
#     else:
#         print("you are elligible to create the banking acc please provide the neccessary documents as mentioned above")
#         return "please seek the help from the staff"
# age=int(input('enter the age:'))
# print(createbankingacc(age)) #this input doesn't meet the base case
# print(__name__)
print("hello world")