# Python Lift (Elevator) Program
# Python Lift Program

current_floor = 0

print("===== LIFT SYSTEM =====")
print("Available floors: 0 to 5")

while True:
    print("\nCurrent Floor:", current_floor)

    destination = int(input("Enter destination floor (0-5): "))

    if destination < 0 or destination > 5:
        print("Invalid floor! Please select between 0 and 5.")

    elif destination == current_floor:
        print("You are already on this floor.")

    elif destination > current_floor:
        print("Lift is going UP...")
        for floor in range(current_floor + 1, destination + 1):
            print("Floor:", floor)
        current_floor = destination
        print("Lift reached floor", current_floor)

    else:
        print("Lift is going DOWN...")
        for floor in range(current_floor - 1, destination - 1, -1):
            print("Floor:", floor)
        current_floor = destination
        print("Lift reached floor", current_floor)

    choice = input("\nDo you want to continue? (yes/no): ").lower()

    if choice != "yes":
        print("Lift system stopped.")
        break