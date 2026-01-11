# slicing of the string
a="hero"
b=a[1]
print(b)



a="shaurab"
count=a.count("a") # counts how many times does the given charater occurs in a string {varaiblename.count("character")} 
print(count)


#    checking whether the given strinf ends with certain character or not using {variablename.endswith()} function
print(a.endswith("rab"))




# slicing of the string {vaiablename[start:end:jump]}
print(a[1:5:1])
print(a[2]) #return what is wrroten inside the index two uaing {variablenaem[indexvalue]}



# #conversion of the first character into upper case i.e capital letter
b="abcdefghijklmnopqrstvwxyz"
c=b.capitalize()
print(c)
print(b[0:24])  # slicing of the string variablename[starting index:ending index]

print(len(b))   # this len() function helps to find out the length of the given string




# #conversion of string into the upper case using .upper() function
d="abcdefghijklmnopqrstuvwxyz"
e=d.upper()
print(e)

# #replace the old sting with the new ones using .replace()function
hr="helllo world"
j=hr.find("world")
print(j)
g=hr.replace("world","baby")
print(g)





#replacing the name and date in the given letter sting format
string=""""
Dear <name>
you got selected!
<date>
"""
print(string.replace("<name>","shaurab").replace("<date>","2026 janauray first")) #we have use both repalce function beacause we want to print the replaced string at once both name and date must be repaced
      
      
      
      
marks="abcccddeefffffff"
print("the kengthof the given string is",len(marks))
g=marks.startswith("abc")
print(g)
h=marks.endswith("fff")
print(h)
b=marks.count("f")
print(b)
print("the uppercase of the given string is:",marks.upper())
e=marks.replace("fffff","aaaaa")
print(e)
j="good boy"
print("the replaced version is",j.replace("good","bad"))



 #this is marks practice set for pytholn chapter 3
# #1) to ask the name of the user and print good afternoon after user name
marks=input("enter your name here:")
print("Good Afternoon",marks)
print(f"Good afternoon,{ marks}") #the use of f decides that the  marks is the string and w have to use that varaibale value here

# #replacing the name and date in the given letter sting format
string=""""
Dear <name>
you got selected!
<date>
"""
print(string.replace("<name>","shaurab").replace("<date>","2026 janauray first")) #we have use both repalce function beacause we want to print the replaced string at once both name and date must be repaced

# #to setect the double space suing find function
b="hello this is   marks good boy"
print(b.find("  "))
print(b.replace("  ",(" ")))

print("hello everyone my name is shaurab \n i\"live in itahari\" two aanpgachhi") 
letter=" Dear Shaurab,\n\tthis python courses is nice.\n Thanks!"
print(letter)
 
 
 
  #special sequence characters 
# #1.) \t used to give the tab space
print("hello \n this \\is\" me\"") #\n is used to give the space  (/"  /")is used to give the double quotes which can be displayed
print("Dear\n hello world\t this is the end of the \"2025\"")
