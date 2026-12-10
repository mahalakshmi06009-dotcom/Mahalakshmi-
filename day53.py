print("🏦 Welcome to Maha Bank ATM!")
print("--------------------------------")

balance = 5000
print(f"Un account la ippo iruka balance: Rs.{balance}")

while True:
    print("\nEnna panna pore?")
    print("1 - Balance Check pannu")
    print("2 - Money Deposit pannu")
    print("3 - Money Withdraw pannu")
    print("4 - ATM la irunthu veliya po (Exit)")

    choice = input("Un choice (1/2/3/4): ")

    if choice == "1":
        print(f"💰 Un balance: Rs.{balance}")

    elif choice == "2":
        amount = int(input("Evlo deposit panna pore? Rs."))
        balance = balance + amount
        print(f"✅ Deposit Success! Puthu Balance: Rs.{balance}")

    elif choice == "3":
        amount = int(input("Evlo withdraw panna pore? Rs."))
        if amount > balance:
            print("❌ Ayyo! Unkitta antha alavuku kasu illa pa!")
        else:
            balance = balance - amount
            print(f"✅ Withdraw Success! Meethi Balance: Rs.{balance}")

    elif choice == "4":
        print("👋 Bye Bye! Thanks for using Maha Bank!")
        break

    else:
        print("❌ Wrong number! 1, 2, 3, 4 la onnu mattum kudu!")
