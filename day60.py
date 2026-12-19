import random

print("1 = Rock, 2 = Paper, 3 = Scissors")

you = int(input("Nee enna choose panra? "))

computer = random.randint(1, 3)

print("Computer choose pannathu:", computer)

if you == computer:
    print("Draw! 😅")
elif (you == 1 and computer == 3) or (you == 2 and computer == 1) or (you == 3 and computer == 2):
    print("Nee Win! 🎉
