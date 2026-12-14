marks= []

marks1=  input("Enter name of marks 1=") 
marks.append(marks1)
marks2=  input("Enter name of marks 2=") 
marks.append(marks2)
marks3=  input("Enter name of marks 3=") 
marks.append(marks3)
marks4=  input("Enter name of marks 4=") 
marks.append(marks4)
marks5=  input("Enter name of marks 5=") 
marks.append(marks5)
marks6=  input("Enter name of marks 6=") 
marks.append(marks6)
marks7=  input("Enter name of marks 7=") 
marks.append(marks6)

print (marks)


# code for balance sheet for resturent

balance = 1000

while True:
    print("\n===== TRANSACTION MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Exit")

    try:
        choice = int(input("Enter your choice (1-3): "))

        if choice == 1:
            try:
                amount = float(input("Enter deposit amount: "))

                if amount <= 0:
                    raise ValueError("Amount must be greater than zero.")

                balance += amount
                print("Deposit successful!")
                print("Current balance:", balance)

            except ValueError as e:
                print("Invalid deposit:", e)

            finally:
                print("Transaction attempt completed.")

        elif choice == 2:
            try:
                amount = float(input("Enter withdrawal amount: "))

                if amount <= 0:
                    raise ValueError("Amount must be greater than zero.")

                if amount > balance:
                    print("Insufficient balance!")
                else:
                    balance -= amount
                    print("Withdrawal successful!")
                    print("Current balance:", balance)

            except ValueError as e:
                print("Invalid withdrawal:", e)

            finally:
                print("Transaction attempt completed.")

        elif choice == 3:
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid menu choice! Please select 1, 2, or 3.")

    except ValueError:
        print("Invalid input! Please enter a numeric menu choice.")
        