# Smart Lift Management System

current_floor = 0
total_floors = 5

while True:

    print("\n===== SMART LIFT SYSTEM =====")
    print("1. Go to a floor")
    print("2. Check current floor")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        destination = int(input("Enter floor (0-5): "))

        if destination < 0 or destination > total_floors:
            print("Invalid floor!")

        elif destination == current_floor:
            print("You are already on this floor.")

        else:
            print("Lift moving...")

            if destination > current_floor:
                print("Moving UP")
            else:
                print("Moving DOWN")

            current_floor = destination

            print("Welcome to floor:", current_floor)

    elif choice == "2":
        print("Current floor:", current_floor)

    elif choice == "3":
        print("Thank you for using the lift!")
        break

    else:
        print("Invalid choice! Try again.")