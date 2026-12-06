# ATM MACHINE PROGRAM

pin = 1234
balance = 5000

print("Welcome to Maha Bank ATM 🏦")

user_pin = int(input("Enter your PIN: "))

if user_pin == pin:
    print("PIN Correct! Welcome!")
    
    while True:
        print("\n--- MENU ---")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print(f"Your Balance is: Rs.{balance}")

        elif choice == "2":
            amount = int(input("How much to withdraw? Rs."))
            if amount <= balance:
                balance = balance - amount
                print(f"Rs.{amount} withdrawn! Please collect cash.")
                print(f"Remaining Balance: Rs.{balance}")
            else:
                print("Sorry! Balance pothala!")

        elif choice == "3":
            amount = int(input("How much to deposit? Rs."))
            balance = balance + amount
            print(f"Rs.{amount} deposited successfully!")
            print(f"New Balance: Rs.{balance}")

        elif choice == "4":
            print("Thank you! Card eduthukonga! Bye! 👋")
            break

        else:
            print("Wrong choice! 1 to 4 kulla kudunga.")

else:
    print("Wrong PIN! Card Blocked! ❌")
