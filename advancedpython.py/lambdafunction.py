# list1 = [2, 4, 5, 6, 7, 8, 9, 1, 11, 14] #list create
# oddno = list(filter(lambda x: x % 2 != 0, list1)) # numbers divisible by 2 filter returns 
# print(f"The list contain the following odd numbers: {oddno}")
# evenno= list(filter(lambda x: x % 2 == 0, list1)) # numbers divisible by 2 filter returns 
# print(f"The list contain the following even numbers: {evenno}")

# # def seperate(x):
# # {
# #      return x%2==0
# }




#join method use case

list_b=["Ram","Geeta"]
final=" love ".join(list_b)
print(final)



#format concept { not used in recent days because the formnatted string concept is introduced}
print("Hello this is me {} and i am here to inform you about your {}".format("Shaurab","Terminal Examination"))


#map ,filter concept in python programming
list1 = [2, 4, 5, 6]
sqlist=list(map( lambda x:x*x,list1))
print(sqlist)


#reduce method minimize or reduce the elements of the iterable acc to the condition applied
from functools import reduce
list1 = [2, 4, 5, 6]
sum_list=(reduce(lambda x,y:x+y,list1)) #reduce return the object and can't be converted to list
print(f"The sum of the elements of the given list is :{sum_list}")
pro_list=(reduce(lambda x,y:x*y,list1)) #reduce return the object and can't be converted to list
print(f"The sum of the elements of the given list is :{pro_list}")


