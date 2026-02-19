# import random
# computer=random.choice([1,2,3])
# my=input("enter your choice(rock:r || paper:p || scissors:s :")
# option={"r":1,"p":2,"s":3}
# rev_option={1:"Rock",2:"Paper",3:"Scissors"}
# my_choice=option[my]
# print(f"\t your choice was {rev_option[my_choice]} \n computer choice was {rev_option[computer]}")
# if computer==my_choice:
#     print("its a draw")
# else:
#     if (computer - my_choice==1) or (computer - my_choice ==-2):
#         print("Opps,You lost the match.")
#     elif(computer- my_choice==-1) or (computer - my_choice==2):
#         print("Congrats,You won the game.")
#     else:
#         print("Error Occured!!!")
        
        
# def sum(a,b):
#     c=a+b
#     return(c)
# a=sum(20,89)
# print(a)

# with open("marks.txt","w") as a:
#     data=a.write("hello world are you ready for the new beginning")

# import random

# # election areas choices
# print("Select the election area:")
# election=random.choice([1,2,3,4,5,6,7,8])
# area={1:"Jhapa-1",2:"Kathmandu",3:"Bhaktapur",4:"Jhapa-5",5:"Chitwan",6:"Rautahat",7:"Dang",8:"Gorkha"}
# print(f"The election area that you have selected is {area[election]}")

# # party choices
# print("Select the party which you want to vote:\n")
# party=random.choice([1,2,3,4,5])
# name={1:"Rastriya Shwotantra Party",2:"Nepali Congress ",3:"CPN-UML",4:"Rastriya Prajatantra Party",5:"Ujjyalo Nepal",6:"Mato"}
# print(f"You have selected {name[party]}")


# def election(leadername="",party=""):
#  result=print(f"You have voted for {leadername} \n and {party}")
#  return(result)
# a=input("enter the leader whom you want to choose:")
# b=input("Enter the party name whom you want to vote :")
# booth=election(a,b)


#to change the score if you cross the previous ones
import random
print("Do you wanna join me to play the game!!!!")
def game():
 mysore=random.randint(1,1000)
 print(f"your score is {mysore}")
 with open("games.txt") as a:
    game=a.read()
    if (game!=""):
        game=int(game)
    else:
    
        game=0
 if mysore>game:
     with open ("games.txt","w") as a:
         game=a.write(str(mysore))
 return(mysore)

game()
# 2.write a program to play the game and update the score in the fike if it exceed the orevious high score
n=int(input("enter the number:"))
for i in range(n):
  for j in range(n-i-1):#n-i-1 is used for printing the spaces in front of the stars
    print(" ",end=" ")
  for j in range(i+1): #even number increasing triangle
    print("*",end=" ")
  print()
  
  
  #pascal triagle pattern
n=int(input("Enter the row size:"))
for i in range(n):
      coef=1
      for j in range(i+1):
          print(int(coef),end=" ")
          coef=coef*(i-j)/(j+1)
      print()  
# Floyd's triangle pattern
n = int(input("Enter the row size:"))
coef=1
for i in range(n):
    for j in range(i + 1):
        print(int(coef), end=" ")  # convert to int for cleaner output
        coef=(coef+1)
    print()
