#file handling 
"""modes of opeaning of files:
a. read mode (r)
b.writemode(w)
c. updatemode(+)
d.append mode(a)

two modes of reading the lines:
readline()-read only one line from the give file
readlines()-read only the given lines from a file and return them in form of list
    """
    
    
#     #opeaning a file in writing mode {opeaning a file in a writing mode creates a new file}
# paragraph = (
#     "Learning Python file input and output is an important step in becoming a better programmer. "
#     "It allows data to be stored permanently, shared between programs, and reviewed later. "
#     "By practicing reading from and writing to files, developers gain a clearer understanding "
#     "of how real-world applications manage information and maintain records over time."
# )

# f=open("practice.txt","w")
# f.write(paragraph)
# f.close()


##opeaning the very same file in read mode to see whats inside the file
# f=open("practice.txt")
# read=f.read()
# print(read)

#using the while loop to print the each lines given in the  file

"""this read line runs until the empty string is achieved {b=""} one line is assigned to empty tring which comes at the end of the lines """


# f=open("practice.txt")
# line=f.readline()#initialize gareko line read gar hoi bhanerw
# while(line!=""):
#     print(line)
#     line=f.readline() #this line is used here to give the contiuity to the loop pheri read gar bhanna ko lagi
# f.close()



##use case of readline function (each line read garxa yeti loop use garney ho bhaney)
# f=open('main.txt')
# line1=f.readline()
# print(line1)
# line2=f.readline()
# print(line2)
# line3=f.readline()
# print(line3)
# f.close()

#with statement-- it is the best way of opeaning the file in reaing or writing mode without closing the file because the with statement automatically close the file as soon as u come out of the with statement block
"""f=open("practice.txt")
line=f.readline()#initialize gareko line read gar hoi bhanerw
while(line!=""):
    print(line)
    line=f.readline() #this line is used here to give the contiuity to the loop pheri read gar bhanna ko lagi
f.close()




modified version :
use of with statement doesn't require the closing of the file
"""

# with open("practice.txt") as f:
#  line=f.readline()#initialize gareko line read gar hoi bhanerw
#  while(line!=""):
#         print(line)
#         line=f.readline() #this line is used here to give the contiuity to the loop pheri read gar bhanna ko lagi

# #exercise related to the file i/o
# #1.write a program to read a poem form a file and find  whether it contains the word twinkle or not
# with open("poem.txt","r") as f:
#     line=f.read()
#     print(line)
#     if("twinkle" in line):
#         print("The word twinkle is present in the given poem")
#     else:
#         print("The word twinkle is not present in the given poem")
        
        
# # 2.write a program to play the game and update the score in the fike if it exceed the orevious high score
# import random
# def game():
#     print("Play game here:")
#     myscore=random.randint(1,100)
#     print(f"Your score is {myscore}")
#     with open("games.txt") as g:
#       games=g.read()
#       if(games!=""):
#           games=int(games)
#       else:
#        games=0
#     if(myscore>games):
#          with open("games.txt","w") as g:
#           games=g.write(str(myscore))
#     return(myscore)
# game()


# # print the multiplication table of numbers from 1 to 10 and store the table of each number in a seperate file

# def tablegenerator(n):
#     table=""
#     for i in range (1,11):
#         table+=f"{n} x {i} = {n*i}\n"
#     with open(f"tables/table_{n}","w") as a:
#         a.write(table)
# for i in range(1,11):
#     tablegenerator(i)


# program which replaces the word donkey present in the given file by any other word



# with open ("donkey.txt") as a:
#         display=a.read()
# print("This is the file content before u made any change:")
# print(display)

# def replace(words,new):#replace the word present in the file with the new one
    
#     with open ("donkey.txt","r") as a:
#         content=a.read()
#         if words in content:
#             content_new=content.replace(words,new)
#             with open ("donkey.txt","w") as a:
#                 a.write(content_new)
#     print("This is the current text of that file:")
#     print(content_new)        
# b=input("Enter the words which u want to replace:")
# a=input("Enter the new words by which u want to replace the old word:")
# replace(b,a)


# try:
#     with open("donkey.txt", "r") as a:
#         display = a.read()
#     print("This is the file content before u made any change:")
#     print(display)

# except FileNotFoundError:
#     print("File not found. Creating a new file.")
#     with open("donkey.txt", "w") as a:
#         a.write("")
#     display = ""

# def replace(words, new):
#     try:
#         with open("donkey.txt", "r") as a:
#             content = a.read()

#         if words in content:
#             content_new = content.replace(words, new)

#             with open("donkey.txt", "w") as a:
#                 a.write(content_new)

#             print("This is the current text of that file:")
#             print(content_new)

#         else:
#             print("The word is not present in the file.")

#     except Exception as e:
#         print("An error occurred:", e)


# b = input("Enter the words which u want to replace: ")
# a = input("Enter the new words by which u want to replace the old word: ")

# replace(b, a)




# #perform the same task for a given number of list of the uncensored words
# uncensored=["kp","prachanda","sher bahadur","Makuney"]
# with open("uncensored.txt","r") as a:
#    content=a.read()
#    for word in uncensored :
#        content=content.replace(word,"."*len(word))
# with open("uncensored.txt","w") as a:
#     a.write(content)
    
    
# #mine a log file and find whether the word python is present or not
# with open ("log.txt") as a:
#     content=a.read()
#     if("python"in content):
#         print("Yes the word pyhton is present in the given log files")
#     else:
#         print("No the word pyhton is not present in the given log file.")
    
# #find the line number where the python word is present in the given log files
# with open("log.txt") as a:
#     lines=a.readlines() #readlines() read the whole file and store the each lines in the list as an elements of the list
# lineno=1
# for line in lines:
#     if("python" in line):
#         print(f"Present in the line {lineno}")
#         break
#     lineno+=1
# else:
#          print("not present")


# """ Question no: to create a program which creates a copy of the given file"""

# with open ("poem.txt") as a:
#     content=a.read()
# with open("copy.txt","w") as a:
#     a.write(content)
#     print(content)
    
    
    

# """ Question no: to create a program which compare the given files and fins out whether their content is same or different"""

# with open ("poem.txt") as a:
#     content=a.read()
#     print("Content of one file:\n")
#     print(f" {content} \n")
# with open("copy.txt",) as a:
#     script=a.read()
#     print("Content of the second file:\n")
#     print(f"{script}\n")
# if(content==script):
#     print("Yes the content of the given files are similar")
# else:
#     print("The content of the given files are't similar")

"""to wipe out the content of the given file"""
with open ("uncensored.txt") as a:
    content=a.read()
    print(content)
with open("uncensore.txt","w")as a:
    a.write("")
    
    
    
    
#multiple fiels accesing 
with (
    open("filehandling.txt", "w") as f,
    open("filehandling1.txt", "w") as a
):
    f.write("Hello from first file")
    a.write("Hello from second file")
with (
    open("filehandling.txt", "r") as f,
    open("filehandling1.txt", "r") as a):
    print(f"{f.read()}")
    print(f"{a.read()}")
    