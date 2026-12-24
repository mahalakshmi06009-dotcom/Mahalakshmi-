import random

print("Dice urutta poriya? Press Enter!")
input()

dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

print("First dice:", dice1)
print("Second dice:", dice2)
print("Total:", dice1 + dice2)

if dice1 == dice2:
    print("Wow! Double! 🎉")
