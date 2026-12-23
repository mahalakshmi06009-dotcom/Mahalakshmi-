print("Maha Quiz Time! 🎉")

score = 0

q1 = input("1. Python-a kandupidicha country enna? ")
if q1.lower() == "india":
    print("Correct! 👏")
    score = score + 1
else:
    print("Wrong! Answer: India")

q2 = input("2. 2 + 2 = ? ")
if q2 == "4":
    print("Correct! 👏")
    score = score + 1
else:
    print("Wrong! Answer: 4")

print("Un total score:", score, "/ 2")
