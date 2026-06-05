# match case is similar to the switch case in c langugage
a = int(input("enter the number:"))


# def operator(value):
#     match value:
#         case 1:
#             print("you are welcome to the erc campus")
#         case 2:
#             print("you got admitted to the erc dharan")


# operator(a)
call = int(input("enter the status of the system:"))


def server_status(status):
    match status:
        case 404:
            print("Error occurred on the system")
        case 101:
            print("Internal server error")
        case 202:
            print("human error")
        case 0:
            print("system error")


server_status(call)

# in terms os superheroes
name = (input("Enter the superhero names:")).lower()



def superhero(value):
    match value:
        case "ironman":
            print("Jarvis, what's the on going status")
        case "captainamerica":
            print("Shielsd activated , team unite together")
        case "spiderman":
            print("Peter paraker welcome to the tony stark Ai intelligence")
        case _:
            print("default superhero name")


superhero(name)

