import random

# Computer oru secret number-a pick panum
secret_number = random.randint(1, 10)
print("I picked a number between 1 and 10! Guess pannu paapom!")

for chance in range(3):
    guess = int(input(f"Chance {chance+1} - Your guess: "))

    if guess == secret_number:
        print("🎉 WOW! Correct! Neenga genius!")
        break
    elif guess < secret_number:
        print("Too low! Konjam perusa sollu...")
    else:
        print("Too high! Konjam chinna number sollu...")
else:
    print(f"Game Over! Correct number was {secret_number}")
