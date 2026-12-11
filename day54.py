import random

print("✊✋✌️ ROCK PAPER SCISSORS GAME!")
print("Nee vs Computer - Yaaru mass nu paapom!")

choices = ["rock", "paper", "scissors"]

while True:
    nee = input("\nUn choice (rock / paper / scissors / exit): ").lower()

    if nee == "exit":
        print("👋 Game Over! Bye bye!")
        break

    if nee not in choices:
        print("❌ Dei! rock, paper, scissors la onnu mattum sollu!")
        continue

    computer = random.choice(choices)
    print(f"Computer choice: {computer}")

    if nee == computer:
        print("😐 Draw! Rendu perum same!")
    elif (nee == "rock" and computer == "scissors") or \
         (nee == "paper" and computer == "rock") or \
         (nee == "scissors" and computer == "paper"):
        print("🎉 WOW! Nee jeyichita! Mass!")
    else:
        print("😅 Ayyo! Computer jeyichiduchu! Thirumba try pannu!")
