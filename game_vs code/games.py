## rock paper scissor game 
"""1 for rock 
2 for sciisor 
and 3 for paper"""

import random

computer = random.choice([1,2,3])
# your_choice = input("Enter your choice between r ,p and s: ")
your_choice = input("\n🎮 Choose your move (r = ✊ | p = 🖐️ | s = ✌️): ").lower()


games = {"r":1, "p":3, "s":2}
revgame = {1:"Rock ✊", 2:"Scissors ✌️", 3:"Paper 🖐️"}

ur_choice = games[your_choice]

print(f"\n🧑 Your choice was {revgame[ur_choice]}")
print(f"💻 Computer choice was {revgame[computer]}\n")

if ur_choice == computer:
    print("🤝 DRAW!!! 😐")
else:
    if(computer==1 and ur_choice==2):
        print("😞 You Lost! 💔")
    elif(computer==1 and ur_choice==3):
        print("🎉 You Won! 🏆🔥")
    elif(computer==2 and ur_choice==3):
        print("😞 You Lost! 💔")
    elif(computer==2 and ur_choice==1):
        print("🎉 You Won! 🏆🔥")
    elif(computer==3 and ur_choice==1):
        print("😞 You Lost! 💔")
    elif(computer==3 and ur_choice==2):
        print("🎉 You Won! 🏆🔥")
    else:
        print("⚠️ Error occurred 😵‍💫")
#same program but using some logic to make it short
    """
    claculate the (computer-ur_choice) if this gives -1 or 2 we lose but if (computer-yr_chhoice) gives -2 or 1 we won
    
    
    
    """
# else:
#     if((computer-ur_choice)==1 or (computer-ur_choice)== -2):
#         print("🎉 You Won! 🏆🔥")
#     elif((computer-ur_choice)== 2 or (computer-ur_choice)== -1):
#         print("😞 You Lost! 💔")
#     else:
#         print("⚠️ Error occurred 😵‍💫")


# import random

# # Computer choice
# computer = random.choice([1, 2, 3])

# # User input
# your_choice = input("\n🎮 Choose your move (r = ✊ | p = 🖐️ | s = ✌️): ")

# # Dictionaries
# games = {"r": 1, "p": 3, "s": 2}
# revgame = {1: "Rock ✊", 2: "Scissors ✌️", 3: "Paper 🖐️"}

# # Convert user input
# ur_choice = games[your_choice]

# # Display choices
# print(f"\n🧑 Your choice was {revgame[ur_choice]}")
# print(f"💻 Computer choice was {revgame[computer]}\n")

# # Game logic
# if ur_choice == computer:
#     print("🤝 DRAW!!! 😐")
# else:
#     if (computer == 1 and ur_choice == 2):
#         print("😞 You Lost! 💔")
#     elif (computer == 1 and ur_choice == 3):
#         print("🎉 You Won! 🏆🔥")
#     elif (computer == 2 and ur_choice == 3):
#         print("😞 You Lost! 💔")
#     elif (computer == 2 and ur_choice == 1):
#         print("🎉 You Won! 🏆🔥")
#     elif (computer == 3 and ur_choice == 1):
#         print("😞 You Lost! 💔")
#     elif (computer == 3 and ur_choice == 2):
#         print("🎉 You Won! 🏆🔥")