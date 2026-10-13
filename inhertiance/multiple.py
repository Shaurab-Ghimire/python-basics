# #multiple inheritance
# class Shield:
#     def shield_power(self):
#         print("Shield protection activated")


# class Jarvis:
#     def ai_system(self):
#         print("Jarvis AI online")


# # Child class inherits from TWO classes
# class Ironman(Shield, Jarvis):

#     def suit(self):
#         print("Iron suit ready")


# # Object
# t = Ironman()

# t.shield_power()
# t.ai_system()
# t.suit()



# #use case of the multiple inheritance
# class frontenddeveloper:

#     @staticmethod
#     def greet():
#         print("Skills of the frontend developer are:")

#     skills = """
# HTML skill
# CSS skill
# JavaScript skill
# React knowledge
# UI design
# Responsive webpage
# Frontend projects
# """

#     def __init__(self, gitname):
#         self.name = gitname

#     def design_ui(self):
#         print("Frontend UI designed successfully")

#     def createweb_page(self):
#         print("Web page created successfully")

#     def work(self):
#         print("Frontend developer is working on UI")


# class backend_developer:

#     @staticmethod
#     def greet():
#         print("Skills of backend developer are:")

#     ideas = """
# Database knowledge
# Python/Node.js knowledge
# API handling
# Authentication system
# Server management
# """

#     salary = 120000

#     def connect_database(self):
#         print("Database connected successfully")

#     def work(self):
#         print("Backend developer is working on server")


# class fullstack(frontenddeveloper, backend_developer):

#     def __init__(self, gitname):
#         super().__init__(gitname)

#     def full_project(self):
#         print("Full stack project completed")


# a = fullstack("itzshaurab")

# print(a.name)

# print(a.skills)
# a.design_ui()
# a.createweb_page()

# print(a.ideas)
# a.connect_database()

# a.full_project()

# a.work()

# print(fullstack.mro())





#using the cnoncept into avengers movie
# =========================================
# Base Class
# =========================================

class avenger:

    team = "S.H.I.E.L.D"

    def assemble(self):
        print("Avengers Assemble!!!")


# =========================================
# MULTILEVEL INHERITANCE
# =========================================

# avenger  ->  ironman  ->  rescuearmor

# Parent Class
class ironman(avenger):

    realname = "Tony Stark"

    def jarvis(self):
        print("Jarvis activated.")

    def fly(self):
        print("Iron Man is flying.")


# Child of ironman
# Here rescuearmor gets properties from BOTH
# ironman and avenger automatically

class rescuearmor(ironman):

    suit = "Mark 50"

    def laser(self):
        print("Laser attack activated.")


# =========================================
# Another Classes
# =========================================

class spiderman(avenger):

    realname = "Peter Parker"

    def webshoot(self):
        print("Web shooters activated.")

    def attack(self):
        print("Spider attack mode activated.")


class thor(avenger):

    realname = "Thor"

    def thunder(self):
        print("Thunder power released.")

    def stormbreaker(self):
        print("Stormbreaker attack activated.")


class hulk(avenger):

    realname = "Bruce Banner"

    def smash(self):
        print("HULK SMASH!!!")


# =========================================
# MULTIPLE INHERITANCE
# =========================================

# rescuearmor + spiderman + thor + hulk
# are inherited together

class ultimateavengers(rescuearmor, spiderman, thor, hulk):

    def ultimateattack(self):
        print("Ultimate Avengers Final Attack Activated!!!")


# =========================================
# Object Creation
# =========================================

a = ultimateavengers()

# =========================================
# Methods from avenger
# =========================================

a.assemble()

print()

# =========================================
# Methods from ironman
# =========================================

a.jarvis()
a.fly()

print()

# =========================================
# Method from rescuearmor
# =========================================

a.laser()

print()

# =========================================
# Methods from spiderman
# =========================================

a.webshoot()
a.attack()

print()

# =========================================
# Methods from thor
# =========================================

a.thunder()
a.stormbreaker()

print()

# =========================================
# Methods from hulk
# =========================================

a.smash()

print()

# =========================================
# Method from ultimateavengers
# =========================================

a.ultimateattack()

print()

# =========================================
# Checking MRO
# =========================================

print(ultimateavengers.mro())