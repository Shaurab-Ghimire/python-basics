class student:
    def __init__(self):
        print("Your duty is to study hard")
    def __init__(self):
        print("keep focus on your goals")
class ram(student):
    def __init__(self):
        super().__init__() # this is used when u want to run the methos of one class in antoher class
        super().__init__()
        print("ram , please focus on your goals")
a=ram()
        
        
#another example
class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()   # calls Parent constructor
        print("Child constructor")

c = Child()
