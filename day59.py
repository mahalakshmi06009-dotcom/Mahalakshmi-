import random

secret = random.randint(1, 10)
print("1 to 10 kulla oru number-a guess pannu!")

guess = int(input("Un guess enna? "))

if guess == secret:
    print("Wow! Correct! 🎉")
elif guess > secret:
    print("Romba perusu, konjam kurachu sollu!")
else:
    print("Romba chinna thu, konjam perusa sollu!")

print("Correct number:", secret)
