a={"name":"shaurab","faculty":"BCT"}
b={"college":"ERC Dharan","Roll":"PUR082BCT079","faculty":"BCE"}
# print(f"The resultant dictionary :{a|b}")
a.update(b)
print(a)
 
 
# with open("marks.txt","w") as f:
#     a=f.write("hello world")
# with open("marks.txt","r") as f:
#     a=f.read()
#     print(a)
    
# #multiple fiels accesing 
# with (
#     open("filehandling.txt", "w") as f,
#     open("filehandling1.txt", "w") as a
# ):
#     f.write("Hello from first file")
#     a.write("Hello from second file")
# with (
#     open("filehandling.txt", "r") as f,
#     open("filehandling1.txt", "r") as a):
#     print(f"{f.read()}")
#     print(f"{a.read()}")
    