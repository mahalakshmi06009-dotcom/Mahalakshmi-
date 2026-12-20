print("1 = Add, 2 = Minus, 3 = Multiply, 4 = Divide")

choice = int(input("Enna panna pora? "))

a = int(input("First number: "))
b = int(input("Second number: "))

if choice == 1:
    print("Answer:", a + b)
elif choice == 2:
    print("Answer:", a - b)
elif choice == 3:
    print("Answer:", a * b)
elif choice == 4:
    print("Answer:", a / b)
else:
    print("Wrong choice!")
