
# class vector:
#     def __init__(self, *components):
#         self.components = components

#     def __len__(self):
#         return len(self.components)

#     def __str__(self):
#         return str(self.components)


# a = vector(6, 7, 9, 10)

# print(a)
# print(len(a))


# class result:
#     def __init__(self,*marks): #*(name of varible ) can take n no of arguments
#         self.marks=marks
        
#     def __len__(self):
#         return len(self.marks)
# a=result(50,34,54,56,78)
# print(f"the length of the given object is:{len(a)}")


# class studentinfo:
#     def __init__(self,**info):
#         self.info=info
#     def show(self):
#        for key, value in self.info.items():
#         print(f"{key}: {value}")
#     # def show(self):
#     #     print(self.info)
        
# a=studentinfo(name="shaurab",marks=80,faculty="BE Computer")
# a.show()


# # uses of the args and kwargs properties in the python
# class mathematics:
#     def __init__(self,*marks):
#        self.marks=marks
#     def __len__(self):
#        return len(self.marks)
# a=mathematics(40,50,60)
# print(f"the length of the given object is : {len(a)}")

# class employeeinfo:
#     def __init__(self,**info):
#         self.info=info
#     def display(self):
#         for key,value in self.info.items():
#             print(f"{key}:{value}")
# a=employeeinfo(name="Ram",id=405,position="Manager")
# a.display()
#----------------------------------------------------------------------
#args uses #args store the information and returns in tuple form so in tuple index is provided
class employeeinfo:
    def __init__(self,*info):
        self.info=info
    def display(self):
        for index,value in enumerate(self.info):
            print(f"{index}:{value}")
a=employeeinfo("Ram",405,)
a.display()