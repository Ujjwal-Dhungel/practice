pin=12345
balance=20_000
print("welcome to the atm program")
print("Insert your card")

pin_input=int(input("enter you pin"))
if pin_input==pin:
    print("Press 1 for cash information")
    print("Press 2 for cash deposit")
    print("Press 3 for cash withdraw")
    print("Press 4 for exist")

    press_input=int(input("Enter your press"))

    if press_input==1:
        print(f"Your Bank balance is :{balance}")
    elif press_input==2:
        deposit_amount=int(input(f"enter you deposit amount"))
        balance=balance+deposit_amount
        print(f"Your new balance is {balance}")
    elif press_input==3:
        amount=int(input("Enter amount to withdraw"))
        balance=balance-amount
        print(f"Remaining balance is {balance}")
    elif press_input==4:
        pass
else:
    print("Enter valid pin")
        
