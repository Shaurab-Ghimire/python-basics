###LOOPS IN PYTHON PROGRAMMING {two types: for loop and while loop}
"""" loops inside the loops (nested for loop)"""
for i in range(0,100): # 1st loop
       print("I am sorry my love")
       for j in range(0,100):#2nd loop (loop inside the loop)
              print("happy birthday closest one")

##while loop syntax and use cases
i=0
while(i<=10):
       print("hello wifey!!!\n")
       for j in range(1):
              print("good to have u in my life\n")
       i=i+1
       
#                         # quick questiion.to print the elements of the given list usig the while loop
i=0
list1=["shaurab",2,"geeta","hari"] #len starts from 1 but the indexing start from 0
while(i<len(list1)):
       print(list1[i])
       i=i+1
       
#              #iteration of the given list tuple and string this sirect iteraion no indexing method is used
for item in list1:
       print(item)
else:
       print("done")
#                    # #uses of break statement
for i in range(13):
       print(i)
       if i==10:
              continue     #the break key word helps to get out of the loop


#  uses of continue statement
for i in range(100):
       if i==10:
              continue
       print(i)
       
# uses of pass
l1=[1,3,4,5]
for i in l1:
       pass #is tells this program to do nothing if we dont use (pass) keyword it will throw an error.





#                                   printing the star model pattern

#1.printing a square(in square the number of rows and column are same so both loops will run up to n times)

"""
* * * *
* * * *
* * * *
"""
n=int(input("enter the number:"))
for i in range(n):
       for j in range(n):
              print("*",end="  ")
       print()
       
       
       
       
# printing a triangle pattern (incresing and decrasing both)


"""
*
**
***
****
****
***
**
*



"""
n=int(input("enter the number:"))
for i in range(n):
       for j in range(i+1):
              print("*",end="  ")
       print()     
# n=int(input("enter the number:"))
for i in range(n):
       for j in range(i,n):
              print("*",end="  ")
       print()
       
       
         
    
 
  
  
  
  
#                          increasing nature of triangle right angled
"""
*
* *
* * *
"""
n=int(input("enter the row number:"))
for i in range(n):
  for j in range(i+1): #even number increasing triangle
    print("*",end=" ")
  print()
  
  
  
  
  
  
  #main concept for handing the loops and printing the spaces
"""
       if we want triangle of decreasing spaces in the beginning of the pattern we use range of (n-i-1) in space printing loop where n is the number of rows that we want and i  the variable for controlling the rows it begins with zero.
       
       
       for increasing triangle of spaces we use i+1 in the range of space printing loop
       
       if you want to give the sapce in the last row as well than use i,n in the rnage of space printing loop
       
       
       Both range(i, n) and range(n - i - 1) produce a visually aligned pyramid, so the “shape” or structure is fine.The difference is purely in the number of leading spaces: i,n print one more spaces in each row
       
       
       """
  
  
#                                 flip right angle trianlge
"""
    *
  * *
* * *  

  """
n=int(input("enter the row number:"))
for i in range(n):
  for j in range(n-i-1):
    print(" ",end=" ")
  for j in range(i+1): #even number increasing triangle
    print("*",end=" ")
  print()
  
  
  
  
   
#                          Hollow square star pattern(hollow square)
"""_summary_ 

* * *
*   *
* * *

  """
n=int(input("enter the row number:"))
for i in range(n):
   if(i== 0 or i==(n-1)):
    print("*" * n,end="")
   else:
    print("*",end="")
    print(" "*(n-2),end="")
    print("*",end="")
   print()
   
   
#                                PASCAL TRIAGLE PATTERN
"""

1
1 1
1 2 1
1 3 3 1
1 4 6 4 1

"""

n=int(input("Enter the row size:"))
for i in range(n):
      coef=1
      for j in range(i+1):
          print(int(coef),end=" ")
          coef=coef*(i-j)/(j+1)
      print()  
   
   
 #                             FLoyd's triangle pattern


"""
1
2 3
4 5 6
7 8 9 10
11 12 13 14 15


"""
n = int(input("Enter the row size:"))
coef=1
for i in range(n):
    for j in range(i + 1):
        print(int(coef), end=" ")  # convert to int for cleaner output
        coef=(coef+1)
    print()

   
   
   
#                            Hollow square  pattern but using nested loop concept
"""_summary_

# * * *
# *   *
# * * *
# { hollo square pattern}
#  """
n = int(input("Enter the row number: "))

for i in range(n):          # row loop
    for j in range(n):      # column loop
        if i == 0 or i == n-1 or j == 0 or j == n-1: # yeti bela materei star print garnu xw aru bela sapce print so using if condition
            print("*", end="")
        else:
            print(" ", end="")
    print()
    
       
       
 #                          star pattern of odd number of stars i.e pyramid
"""
    *
  * * *
* * * * * 
 
 
"""
n=int(input("enter the row number:"))
for i in range(n):
  for j in range (n-i-1):# triangle of spaces
    print(" ",end=" ")
  for j in range(2*i+1): #even number increasing triangle
    print("*",end=" ")
  print()
  
  
 #increasing pattern {odd number}
# """
#     *
#   * * *
# * * * * * 
# # """
# n=int(input("enter the number:"))
# for i in range(n):
#        for j in range(i,n): #prints the decreasing triangle of sapces
#               print("  ",end=" ")
#        for j in range(2*i+1): #prints the star
#               print("*",end="  ")
#        print()





#decreasing pattern
"""
* * * * *
  * * *
    *

"""
#i always start from zero
n=int(input("enter the number:"))
for i in range(n):
       for j in range(i):
              print("  ",end=" ")
       for j in range(2*(n-i)-1):
              print("*",end="  ")
       print()
       
       
       
#            diamond pattern using the two pyramids increasing and decreasing ones
"""
    *
  * * *
* * * * * 
* * * * *
  * * *
    *



"""

n=int(input("enter the number:"))
for i in range(n):
       for j in range(i,n): # printing the triangles of spaces
              print("  ",end=" ")
       for j in range(2*i+1): #printing the star in the increasing order
              print("*",end="  ")
       print()
# for i in range(n):
       for j in range(i+1): #prints the decreasing triangle of sapces
              print("  ",end=" ")
       for j in range(2*(n-i)-1): #prints the star
              print("*",end="  ")
       print()



#  #same concept but not a square    

"""

    *         *    
  * * *     * * *
* * * * * * * * * *
 

"""   
n=int(input("enter the number:"))
for i in range(n):
       for j in range(i,n): #prints the decreasing triangle of sapces
              print("  ",end=" ")
              
       for j in range(2*i+1): #prints the star
              print("*",end="  ")
              #GAP BETWEEN THE TWO TRIANGLES
       for j in range(2*(n-i-1)):
        print("  ",end=" ")
        
        

#same pattern but with different logics

"""

    *         *    
  * * *     * * *
* * * * * * * * * *
 

"""   
n = int(input("enter the number: "))

for i in range(n):

#     # Left triangle
    for j in range(n - i - 1):
        print("  ", end="")
    for j in range(2*i + 1):
        print("* ", end="")

    # Middle gap (must shrink)
    for j in range(2*(n - i - 1)):
        print("  ", end="")

    # Right triangle
    for j in range(2*i + 1):
        print("* ", end="")

    print()


#printing a multipication table of numbers entered by the users
n=int(input("enter the number which multiplication table u want:"))
for i in range (1,11):
       print(f"{n} x {i} = {n*i}") #here use of the f is because we can use the variable inside the quotes and it display its value
       
       """"
       if i don't use f : print("{n}*{i}=",n*i) the output of this code will be : {n}*{i}= 2*1 means no variable value is passed to n and i which is wriiten inside the quotes because python treat it as string but if we use f than it pass the respective variable values
       """ 
       
       
       
       
       
       
#to print the names form the given list which starts with s
l1=["harry","shaurab","shyam","sohan"]
for i in l1:
       if(i.startswith("s")): # only print those string which start form "s"
              print(i)
       
       
       
       
       
#              multiplication table using while loop
n=int(input("enter the number:"))
i=1
while(i<=10):
  print(f"{n}X{i}={n*i}")
  i=i+1
  
  
  
#           prime or composite
n=int(input("enter the number:"))
count=0
for i in range(1,n+1):
  if(n%i==0):
      count=count+1
      
if(count==2):
  print("the number u entered is prime.")
else:
  print("the number u have entered is composite ones.")
  
  
  
  
# #                                 sum of first 10 natural numbers
print("Natural number sum calculation:")
i=1
n=int(input("enter the number up to which u want the sum:"))
sum=0
while(i<=n):
  sum=sum+i
  i=i+1
print("the sum of the first 10 natural number is ",sum)





#                         factorial of a given number
print("Factroial calculation:")
n=int(input("enter the number:"))
mul=1
for i in range(1,n+1):
  if(i<=n):
    mul=mul*i
print(f"the factorial of the given number i.e {n} is {mul}")
    
    
  
    
    
    
#                                 multiplication of the given number using for loop in reverse pattern
"""_summary_
10 1      here all the sum is 11: 10 in place of 1 -{(11-i)} because i start from 1 (11-1)=10
 9  2
 8  3
 7  4
 6  5
 5  6
 4  7
 3  8
 2  9
 1  10
 """
n=int(input("enter the number:"))
for i in range(1,11):
  print(f"{n}x{11-i}={n*(11-i)}")
