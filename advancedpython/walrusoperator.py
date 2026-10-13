# it carries out the two expression at a time
# if (n:=len([1,2,3,4,5]))>4:
#     print(f"The length of the given list is {n} ")
# else:
#     print(" case is complicated")
    
# name=input("ENter the name:")
# if len(name)>6:
#     print("Hello world")
    
# if(marks:=int(input("Enter the marks of the student:")))>80:
#     print("Congrats you have secured good marks.")

def sum(a:int,b:int)->int:
    return a+b
a=sum(5,9)
print(f"The sum of the given numbers is :{a}")


def diff(a:int,b:int)->int:
    return a-b
g=diff(2,4)
print(f"The diff of the given number is :{g}")


def readname(name:str):
    return name
a=readname("shaurab")
print(a)