#open three files and check whether the file is present or not
# try:
#     with (
#     open ("filehandling.txt","r") as f,
#     open ("filehandling1.txt","r") as f1,
#     open ("filehandling2.txt","r") as f2
#     ):
#         pass
#     print("this is the execution  of the try block")
# except FileNotFoundError:
#     print("please create a file the file you want to open doesn't exists")
# finally:
#     print("program execution completed")
    
    
#to print the desired locatio index elements form the given list
# lists=[1,2,3,4,5,6,7,8]
# for index,items in enumerate(lists):
#     if index==0 or index==4:
#         print(items)

#using the list comprehension print the table of the user entered number
#----------------------------------
#multiplication table generator
#----------------------------------------
num=int(input("Enter the number:"))
table=[num*i for i in range(1,11)]
print(f"The table of {num} is : {table}")
sq_table=[items*items for items in table]
print(f"The square of the given table is:{sq_table}")
# with open("filehandling.txt", "w") as f:
    # pass
with open("filehandling.txt", "a") as f:
    f.write(f"The table of {num} is : {str(table)}\n")




# #divide any number by zero and use exception case to display infinte
# a=int(input("Enter the number:"))
# b=int(input("Enter the number:"))
# try:
        
#     result=a/b
#     print(f"The division of {a} by {b} is :{result}")
# except ZeroDivisionError:
#     print("error occured : Infinite ")
# finally:
#     print("program execution completed")

