# ATM System

print("🤑🤑🤑🤑 Eman ATM System 🤑🤑🤑🤑")

balance_input = input("Enter your account balance: ")

# Edge case: balance is text
if not balance_input.replace(".", "", 1).isdigit():
    print("Invalid input! Please enter a valid balance.")
else:
    balance = float(balance_input)

    # Edge case: negative balance
    if balance < 0:
        print("Invalid balance! Balance cannot be negative.")
    else:
        withdraw_input = input("Enter amount to withdraw: ")

        # Edge case: withdraw is text
        if not withdraw_input.replace(".", "", 1).isdigit():
            print("Invalid input! Please enter a valid amount.")
        else:
            withdraw = float(withdraw_input)

            # Edge case: withdraw is 0
            if withdraw == 0:
                print("Invalid! Withdrawal amount cannot be zero.")

            # Edge case: withdraw is negative
            elif withdraw < 0:
                print("Invalid! Withdrawal amount cannot be negative.")

            # Edge case: withdraw more than balance
            elif withdraw > balance:
                print(f"Insufficient funds! Your balance is #{balance:,.2f}")

            else:
                balance = balance - withdraw
                print(f"Withdrawal successful!")
                print(f"Amount withdrawn: #{withdraw:,.2f}")
                print(f"Remaining balance: #{balance:,.2f}")