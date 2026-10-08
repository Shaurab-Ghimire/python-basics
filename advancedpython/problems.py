# use case of the format fucntion
# name=input("Enter the name:")
# Marks=input("Enter the marks:")
# ph_num=int(input("Enter the phone number:"))
# print("Name:{} \n Marks:{} \n Phonenumber:{}".format(name,Marks,ph_num))


# seven=[ str (7*i) for i in range(1,11)] # (7*i) it is the output and its datatype int so converting it to the string datatype
# result="\n".join(seven) #join method is used for the string
# print(result)


# filtering the list and finding the numbers divisible by 5

# seven=[(7*i) for i in range(1,15)]
# print(seven)
# result=list(filter(lambda x:x%5==0,seven))
# print(f"The numbers divisible by five are:{result}")

# using the reduce method
from functools import reduce

seven = [(7 * i) for i in range(1, 3)]
print(seven)
# def greater(a,b):
#     if a>b:
#         return a
#     else:
#         return b
# result=reduce(greater,seven)
result = reduce(lambda x, y: x * y, seven)
# print(f"the greatest  number from the given list is:{result}")
print(f"the product of the elements of the given list is:{result}")
