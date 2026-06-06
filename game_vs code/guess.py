# import random

# ready = input("Are you ready to start the game? (yes/no): ").lower()

# if ready == "yes":
#     print("Game starts now!")
#     # game code here
#     print("Guess the number between the range 1-10000")
#     number = random.randint(1, 10000)
#     choice = int(input("enter your guess number:"))
    # while number != choice:
    #     if choice < number:
    #         print("Try higher number !!!!")
    #     elif choice > number:
    #         print("Try lower number!!!")
    #     # asking again
    #     choice = int(input("Enter your guess again: "))

    #     print("Well done! Your guess is right, congrats!!!")
import random

print("🎮 Welcome to the Number Guessing Game 🎮")

ready = input("👉 Are you ready to start the game? (yes/no): ").lower()

if ready == "yes":

    print("\n🚀 Game Starts Now!")
    print("🔢 Guess the number between 1 - 100")

    number = random.randint(1, 100)

    guesses = 0

    while True:


        guesses += 1

        choice = int(input("\n🎯 Enter your guess: "))

        if choice < number:
            print("📉 Too low! Try a higher number 🔥")

        elif choice > number:
            print("📈 Too high! Try a lower number ❄️")

        else:
            print(f"\n🎉 Correct Answer!")
            print(f"🏆 You guessed the number in {guesses} attempts!")
            print("👏 Congrats Champion 😎")
            break

else:
    print("😢 Okay! Come back when you're ready.")
