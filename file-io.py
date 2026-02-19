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

#exercise related to the file i/o
#1.write a program to read a poem form a file and find  whether it contains the word twinkle or not
with open("poem.txt","r") as f:
    line=f.read()
    print(line)
    if("twinkle" in line):
        print("The word twinkle is present in the given poem")
    else:
        print("The word twinkle is not present in the given poem")
        
        
# 2.write a program to play the game and update the score in the fike if it exceed the orevious high score
import random
def game():
    print("Play game here:")
    myscore=random.randint(1,100)
    print(f"Your score is {myscore}")
    with open("games.txt") as g:
      games=g.read()
      if(games!=""):
          games=int(games)
      else:
       games=0
    if(myscore>games):
         with open("games.txt","w") as g:
          games=g.write(str(myscore))
    return(myscore)
game()