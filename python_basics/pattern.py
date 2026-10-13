# n=int(input("enter the height of first triangle :"))
# m=int(input("Enter the size of second triangle"))
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()
        
# for i in range(m):
#     for j in range(i+2):
#         print("*",end=" ")
#     print()

# n=int(input("enter the number:"))
# for i in range(n):
#        for j in range(i+1):
#               print("  ",end=" ")
#        for j in range(2*(n-i)-1):
#               print("*",end="  ")
#        print()
       
# #  cross pattern using stars
# n=int(input("Enter an odd number:"))
# for i in range (n):
#     for j in range(n):
#         if(i==j or i+j==n-1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
    
 
  #pascal triagle pattern
n=int(input("Enter the row size:"))
for i in range(n):
      coef=1
      for j in range(i+1):
          print(int(coef),end=" ")
          coef=coef*(i-j)/(j+1)
      print()  
# # Floyd's triangle pattern
# n = int(input("Enter the row size:"))
# coef=1
# for i in range(n):
#     for j in range(i + 1):
#         print(int(coef), end=" ")  # convert to int for cleaner output
#         coef=(coef+1)
#     print()