
n =int(input("enter the number:"))
for i in range(n):
       for j in range(i,n): # printing the triangles of spaces
              print("  ",end=" ")
       for j in range(2*i+1): #printing the star in the increasing order
              print("*",end="  ")
       print()

for i in range(n):
       for j in range(i+1):
              print("  ",end=" ")
       for j in range(2*(n-i)-1):
              print("*",end="  ")
       print()
       