 #lists and tuples {they are used to stored the set of the datas of every data types i.e int,string,float}
l1=[1,3,4,2,5,5,5,6,"ram","hari"]#lists are mutable and every elements has its own index values

#lists methods { hepls to modify the existing lists }
print(len(l1)) #this hepls to print the length of the string
print(l1.count(4)) #this helps to count the number of occurance of the elements
print(l1.reverse()) #this helps to reverse the existing lists
q=l1.append(12)
print(l1)
print(l1.sort())



#tuple and its methods { they are not mutable like the lists we cant modify the tuple}
# """"tuple are not mutable each elements in the tuples in indexed and tuple is defined or declared using the small brackets datas can be duplicated multiples times

# # methods of tuple:
# .index()
# .count()
# + = it is used to add the two tuples
# a*3= list a ko elements lai 3 times lekhxa
#tuple slicing

a=(1,2,1,1,1,2,3,4,5,"harry","ram")
b=(1,3,4,5,6,2)
print(a.count(1))
print(a.index(0))
c=a+b

#tuple packing and unpacking
tuple=("ram","001","itahari")
name,roll,place=tuple
print(name)
print(roll) 
print(place ) 




# harry lists and tuples { lsits: they are mutable modify garna}
l=[1,2,4,5,6,6]
print(type(l))
l.pop(5) 
# # l[0]="apple" #list changed the existing value and replaced by another
print(l)
# # print(l[0:3]) #list slicing just like the string
marks=(2,3,4,4,4,4,4,5,6)
b=(10,11)
c=marks+b
d=marks*3
print(d)
print(c)
print(type(marks))
print(marks.index(5))
print(marks.count(4))
print(marks[0])
print()
print(10 in b)
print(15 in b)

#tuple means collection od different data types in small bracket
e=(1,2,2,"ram","hari")
g=(1,30.00,12)
#tuple is immutable we can't modify the existing tuple we can use tuple method to create marks new tuple just like the string
print(type(e)) 
print(e.count(2))
print(e.index("ram"))
print(e+g) #concatination of the tuple
print(e*3)

# #to store the fruits name entered by the user in marks lsit
fruit=[]
f1=input("enter the fruit name")
fruit.append(f1)
f2=input("enter the fruit name")
fruit.append(f2)
f3=input("enter the fruit name")
fruit.append(f3)
f4=input("enter the fruit name")
fruit.append(f4)
f5=input("enter the fruit name")
fruit.append(f5)
f6=input("enter the fruit name")

fruit.append(f6)
print(fruit)


#TO DISPLAY THE MARKS OF THE SIX STUDENTS AND SORT THEMININCREASING ORDER using lists
marks=[]
f1=int(input("enter the marks:"))
marks.append(f1)
f2=int(input("enter the marks:"))
marks.append(f2)
f3=int(input("enter the marks:"))
marks.append(f3)
f4=int(input("enter the marks:"))
marks.append(f4)
f5=int(input("enter the marks:"))
marks.append(f5)
f6=int(input("enter the marks:"))
marks.append(f6)
f7=int(input("enter the marks:"))
print(marks)
marks.sort()
print(marks)
print(type(marks))


# list containing only strings
a=["ram","hari","sita","gita"] #alphabetical order arrangement 
a.sort()
print(a)
# #to find the sumof the elements in the given list
b=[1,2,3,4]
print(len(b))
print("the sum of the elemets in the give list is",sum(b))
c=b[0]+b[1]+b[2]+b[3]
print("the sum of the elements of the given list is",c)
# #count function is used to count the no of occurance of any elements in the given tuple or list
d=(0,0,0,0,0,2,3)
print(d.count(0))
print(d.index(0))
print(len(d)) #helps to find out the length of the givn list or tupple
print(4 in d) #it check whether the data in present in the given tuple or not if present it returns true value otherwise returns false ones




