# HOTEL RECEPTION SYSTEM

rooms = {
    101: "Empty",
    102: "Empty",
    103: "Empty",
}

def show_rooms():
    print("\n--- Room Status ---")
    for room, status in rooms.items():
        print(f"Room {room} : {status}")
    print("-------------------")

while True:
    print("\n1. Check-in")
    print("2. Check-out")
    print("3. Show Rooms")
    print("4. Exit")
    
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter guest name: ")
        room_no = int(input("Enter room no (101, 102, 103): "))
        if room_no in rooms and rooms[room_no] == "Empty":
            rooms[room_no] = name
            print(f"{name} checked in to Room {room_no} successfully!")
        else:
            print("Sorry, Room is already full or invalid!")

    elif choice == "2":
        room_no = int(input("Enter room no to check-out: "))
        if room_no in rooms:
            rooms[room_no] = "Empty"
            print(f"Room {room_no} is now Empty. Thank you!")
        else:
            print("Invalid Room!")

    elif choice == "3":
        show_rooms()

    elif choice == "4":
        print("Thank you! Bye!")
        break

    else:
        print("Wrong choice, try again!")
