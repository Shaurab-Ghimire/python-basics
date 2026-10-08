# 1.create a class two d vector and use it to create another class representing 3d vector


# class twod:
#     def __init__(self,i,j):
#         self.i=i
#         self.j=j
#     def show(self):
#         print(f"the vector is {self.i}i+{self.j}j")
# class threed(twod):
#     def __init__(self, i, j,k):
#         super().__init__(i, j)
#         self.k=k
#     def show(self):
#         print(f"the vector is {self.i}i+{self.j}j+{self.k}k")
# a=threed(1,2,3)
# a.show()
# b=twod(1,2)
# b.show()


# class animals:
#     property="color"

#     def kingdom(self):
#         print("The animal falls under the kingdom mamals ")
# class pets(animals):
#     def nature(self):
#         print("The pets are sweet and innocent")
#     def __init__(self,name):
#           self.name=name
# class dog(pets):
#     def __init__(self, name, color):
#         super().__init__(name)
#         self.color=color

#     def bark(self):
#         print("the primary work of a dog is to bark and guard the home")
# a=dog("oreo",4)
# a.kingdom()
# a.bark()
# a.nature()


# class Employee:
#     salary = 150000

#     def __init__(self, hrs):
#         self.hrs = hrs

#         if self.hrs > 4:
#             Employee.change_salary()
#         else:
#             print("hardluck!!!!")

#     @classmethod
#     def change_salary(cls):
#         cls.salary = 2000000
# a=Employee(5) #base condition valid
# print(a.salary)#output= 2000000 change salary function is encounterd

# use of the operator overloading

# class mathematics:
#     def __init__(self,num):
#         self.num=num
#     def __mul__(self, other):
#         return self.num* other.num
#     def __add__(self, other):
#        return self.num + other.num
#     def __sub__(self, other):
#        return self.num - other.num


# a=mathematics(45)
# b=mathematics(60)
# print(f"the  sum of the given objects is {a+b}")
# print(f"the  difference of the given objects is {a-b}")
# print(f"the mltiplication of the given number is {a*b}") # python reads the follwing as a__mul(b)
# print(f"the mltiplication of the given number is {a*b}") # python reads the follwing as a__mul(b)
# print


# create a class employee and salary and increament
# class employee:
#     salary=12500
#     increament=20
#     @property#because of the property the function is treated as a normal variable (attribute) of the class
#     def salaryafterincreament(self): #getter
#         return f" The salary after increament is:{(self.salary +self.increament)} "
#     @salaryafterincreament.setter #setter
#     def salaryafterincreament(self,salary):
#         self.increament=(salary-self.salary)
#         return self.increament
# a=employee()
# print(a.salary)
# print(a.salaryafterincreament)
# a.salaryafterincreament=12520 #when we set the value to the ssalary after increament the setter fucntion is being called

# print(f" The increament is done by adding :{a.increament}")
# class complex:

#     def __init__(self, a, b):
#         self.a = a
#         self.b = b

#     @property
#     def num(self):
#         return f"The complex number given is: {self.a} + {self.b}i"

#     def __add__(self, other):
#         real = self.a + other.a
#         imag = self.b + other.b
#         return f"The sum of the given complex number is: {real} + {imag}i"

#     def __mul__(self, other):
#         real = (self.a * other.a) - (self.b * other.b)
#         imag = (self.a * other.b) + (self.b * other.a)
#         return f"The product of the given complex number is: {real} + {imag}i"


# x = complex(2, 4)
# y = complex(2, 4)

# print(x.num)
# print(y.num)

# print(x + y)
# print(x * y)


# # use case of __str__ dunder method in the above program
# class complex:
#     @staticmethod
#     def problem():
#         print("This is complex number problem:")
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b

#     def __str__(self):
#         return f"{self.a} + {self.b}i"

#     def __add__(self, other):
#         real = self.a + other.a
#         imag = self.b + other.b
#         return complex(real, imag) #return a new obj complex(5,9) as a result

#     def __mul__(self, other):
#         real = (self.a * other.a) - (self.b * other.b)
#         imag = (self.a * other.b) + (self.b * other.a)
#         return complex(real, imag)

# complex.problem()
# x = complex(2, 4)
# y = complex(3, 5)

# print("Sum =", x + y)
# print("Product =", x * y)


# class vector:
#     def __init__(self, x, y, z):
#         # Constructor → initializes object attributes
#         self.x = x
#         self.y = y
#         self.z = z

#     def __add__(self, other):
#         # This method runs when we use +
#         # Example: a + b

#         # Adding corresponding components
#         a = (self.x + other.x)
#         b = (self.y + other.y)
#         c = (self.z + other.z)

#         # Returns a NEW vector object
#         # NOT a string
#         # NOT a tuple
#         # It returns: vector(a, b, c)
#         return vector(a, b, c)

#     def __str__(self):
#         # This method is automatically called
#         # whenever we print an object

#         # It must return a STRING representation
#         return f"The given vector is: {self.x}i + {self.y}j + {self.z}k"


# # Creating objects
# a = vector(6, 7, 9)
# b = vector(1, 1, 1)

# # Step 1:
# # a + b triggers __add__()
# # returns → vector(7, 8, 10)

# # Step 2:
# # print() cannot print object directly in readable form
# # so Python automatically calls __str__()

# print(f"{a+b}")


# # ---------------------------------------------------------
# # use case of add and mul method in case of the vector
# # ------------------------------------------------------


# class vector:
#     def __init__(self, x, y, z):
#         # Constructor → initializes object attributes
#         self.x = x
#         self.y = y
#         self.z = z

#     def __add__(self, other):
#         # This method runs when we use +
#         # Example: a + b

#         # Adding corresponding components
#         a = self.x + other.x
#         b = self.y + other.y
#         c = self.z + other.z

#         # Returns a NEW vector object
#         # NOT a string
#         # NOT a tuple
#         # It returns: vector(a, b, c)
#         return vector(a, b, c)

#     def __mul__(self, other):
#         # This method runs when we use +
#         # Example: a + b

#         # Adding corresponding components
#         return (self.x * other.x) + (self.y * other.y) + (self.z * other.z)

#         # Returns a NEW vector object
#         # NOT a string
#         # NOT a tuple
#         # It returns: vector(a, b, c)
#         return vector(a, b, c)

#     def __str__(self):
#         # This method is automatically called
#         # whenever we print an object

#         # It must return a STRING representation
#         return f"{self.x}i + {self.y}j + {self.z}k"


# # Creating objects
# a = vector(6, 7, 9)
# b = vector(1, 1, 1)

# result = a + b
# dot = a * b

# print(f"Sum of the given vectors is: {result}")
# print(f"Dot product of the given vectors is: {dot}")

# #-----------------------------------------------
# #use case of the len function {--len--(self) method}
# #---------------------------------------------------

# class students:
#     def __init__(self, name):
#         self.name = name

#     def __len__(self):
#         return len(self.name)


# a = students("Shaurav")

# print(len(a))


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

class employeeinfo:
    def __init__(self,**info):
        self.info=info
    def display(self):
        for key,value in self.info.items():
            print(f"{key}:{value}")
a=employeeinfo(name="Ram",id=405,position="Manager")
a.display()
            
        