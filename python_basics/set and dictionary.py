 #dictionary and sets
# """"
# dictionary is the collection of the order pair values 
# a={"key":"values", is used syntax 
    
# }

# dictionary is mutable just like the lists means we can modify the existing ones 
# the key used in the dictionary must be unique (duplicated hunu hudeina)

# """
a={
    "name":"shaurab",
    "rollno":23,
    "courses":"bct"
}
b=a.get("name")  
c=a["courses"]
d=a.pop("name")
e=a.popitem()
a["name"]="ram" #particular key ko value change garna
print(a)
a["section"]="ram" #new key values assign garney
a

#pop means delete-- .poplist() removes the lastly added key values pair and store the removed key values in form of tuples
""""
a["name"] - this returns error if it doesnt find the given key in the dictionary
.get returns none if it doesnt find the given key and the values of the respective key
#"""
#dictionaries and sets in python
a= {"name":"shaurab",
    "Roll":79,
    "Courses":"BCT",
    "semester":"1st sem"
  }
b=a.pop("name")
print(b)
c=a.popitem()
print(c)
d=(a.pop("b"))
vary=a.popitem()
print(vary)
print(a)
value=a.pop("marks","notfound")
print(d)
print(value)
c=a["shaurab"]
print(c)
print(a["b"])
print(a["shaurab"])

#           sets topic start


"""
sets are written inside the curly brackets like the dictionary but the elements in the sets can't be duplicated 
sets are unordered and unindexed and we cant change the elements form the existing set we can add or remove the elements form the sets
"""
a={} #this is used to create a empty dictionary
print(type(a))
b=set() #this is used to create a empty set
print(type(b))


# #set declare
a={1,2,4,5,6,7,8,8}
print(a)#in the given sets there is two 8 but it display only one because the elements can be duplicated
b={1,4,5,6,7}

"""
sets methods:
1.len()
2.sets.add() //only one argument at a time
3.sets.replace() // only one argument at a time
4.sets.update([]) //we can add multiples elements at once using update method
5. sets.union(sets)
6.sets.intersection(sets)
"""
print(len(a))
print(len(b))
print(a.union(b))
print(a.intersection(b))
print(a-b) # a ma bhako elementa jun b ma xoina tyo return garaxa
print(b-a) #b ma bhako elements jun a ma xoina tyo return
a.add(45)
print(a) 
a.remove(45)
print(a)
a.update([1,20,45,44])
print(a)


# practic set related to the dictionary and sets
#1.nepali words and therir english translation ask user to input 
words={
"sahayog":"help",
"aalo":"potato",
"musa":"mouse",
"kursi":"chair"   
    
}
word=input("enter the word which meaning you want:")
a=words.get((word))
print(a)
print(words[word])


#2.take input from the user and display it into the set
a=set() #empty set define

f1=int(input("enter the number:"))
f2=int(input("enter the number:"))
f3=int(input("enter the number:"))
f4=int(input("enter the number:"))
f5=int(input("enter the number:"))
f6=int(input("enter the number:"))
f7=int(input("enter the number:"))
f8=int(input("enter the number:"))
f9=int(input("enter the number:"))
a.update([f1,f2,f3,f4,f5,f6,f7,f8,f9]) #.update add multiples values at once .update([values])




# #3.checking that the set can have 18 as an int and "18" as a string also
a.update(["18",18])
print(a)

# #set ex.4
s=set() #null set
s.add(20)
s.add(20.25)
s.add("20")
print(s)
print(len(s))

#ex.5 what is the type of s={}
s={}
type(s)#reuturns emptydict type s=set() emptyset


# #ex.6 create am empty dictinoary and alow four friends to enter their favourite language 
a={}
name=input("enter your name:")
f1=input("enter the favourite language:")
a.update({name:f1})
name=input("enter your name:")
f1=input("enter the favourite language:")
a.update({name:f1})
name=input("enter your name:")
f1=input("enter the favourite language:")
a.update({name:f1})
name=input("enter your name:")
f1=input("enter the favourite language:")
a.update({name:f1})
print(a)




# #ex.7
"""
    if in the given dictionary if the names of the two friends is same k hunxa??
    we have use the update method so the latest language will se setup in that name by updating the previous language
    ex."harry":"js"
    .update({"harry":"c"})
    output
    {"harry":"c"}
    """
    
#     #ex.8 in the above given ex if the language of the two friend is same that what will happen?
"""
no thing will happen because the language is not set as the key it is the value the key must be unique otherwise it will update the recent values else if values are same no thing will happen 
    
"""

# #exz.9 can u change the values of the list in the given set
a={[1,2,3],2,3,4} 
"""
we can't include the list inside the sets because the list are mutable and not hashable and the elments inside the sets must be immutable and hashable we can include the tuple because it is immutable and hashable
"""



#we canchange the type of collection
''' we can convert the list-tuple ,sets-list,tuple-sets and vice versa but we cant convert the list sets or tuple directly to the dictionary because it contains the key values pair inside the dictionary  but we can make the two list/tuple/sets and merge them using the zip function
# '''
a=(1,2,3)
b=("ram","hari","shyam")
d=dict(zip(b,a))
print(d)

c={1,2,3,4}
f={"a","b","c","d"}
g=dict(zip(f,c)
       )
print(g)