# marks = [100, 67, 67, 45, 64, 89]
# for index,value in enumerate(marks):
#     print(f"Index {index} : {value}")

# # in case of the dictionary
# info = {"name": "ram", "faculty": "BCT"}
# for index, (key, value) in enumerate(info.items()):
#     print(f"Index {index} : {key},{value}")


# # in case of the string
# a = "python"
# for index, char in enumerate(a):
#     print(f"Index {index} : {char}")


#list comprehensions
lists=[1,2,3,4,5,6,7,8]
squaredlist=[]
for items in lists: # another trick:squaredlist=[items*items for items in lists]
    print(items)
    squaredlist.append(items*items)
print(squaredlist)

# for items in lists:
#     print(items)
#     squaredlist.append(items*items)

# this can be replaced by 

lists=[1,2,3,4,5,6,7,8]
squaredlist=[items*items for items in lists]
print(squaredlist)
