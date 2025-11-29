try:
    # Initial setup
    CORRECT_PIN = "1607"
    attempts_left = 3
    balance = 10000  # initial balance in rupees (or chosen currency)
    WITHDRAW_LIMIT = 2000  # per-transaction withdrawal limit

    # First, require PIN entry with max 3 attempts
    while True:
        pin = input("Enter your 4-digit PIN: ").strip()
        if pin == CORRECT_PIN:
            print("PIN accepted. Logged in successfully.\n")
            break
        else:
            attempts_left -= 1
            if attempts_left > 0:
                print(f"Incorrect PIN. Attempts left: {attempts_left}\n")
            else:
                print(
                    "Incorrect PIN. You have been blocked due to 3 incorrect attempts."
                )
                print("Please contact your bank branch to unblock your account.")
                # Blocked — stop program
                raise SystemExit

    # Logged in — show balance and withdrawal option(s)
    while True:
        print("ACCOUNT MENU")
        print("-------------")
        print("1. Show Current Balance")
        print("2. Withdraw Money")
        print("3. Exit")
        choice = input("Enter Your Choice (1/2/3): ").strip()

        if choice == "1":
            print(f"\nCurrent Balance: {balance}\n")

        elif choice == "2":
            # Withdraw flow
            print(f"\nNote: Maximum allowed per withdrawal = {WITHDRAW_LIMIT}")
            try:
                amt_raw = input("Enter amount to withdraw: ").strip()
                amt = int(
                    float(amt_raw)
                )  # accept '1000' or '1000.0' but use integer amounts
            except:
                print("Invalid amount entered. Please enter a numeric value.\n")
                continue

            if amt <= 0:
                print("Enter an amount greater than 0.\n")
                continue

            if amt > WITHDRAW_LIMIT:
                print(
                    f"Cannot withdraw more than {WITHDRAW_LIMIT} in a single transaction.\n"
                )
                continue

            if amt > balance:
                print("Insufficient balance for this withdrawal.\n")
                continue

            # Perform withdrawal
            balance -= amt
            print(f"\nPlease collect your cash: {amt}")
            print(f"Remaining Balance: {balance}\n")

            # After withdrawal ask if they want to withdraw again or go back to menu
            again = input("Do you want to withdraw again? (Y/N): ").strip().upper()
            if again == "Y":
                # loop returns to top of account menu; we will directly continue to withdrawal again
                # to keep style simple, just continue (the menu will show again)
                continue
            else:
                print("Returning to account menu...\n")

        elif choice == "3":
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid Choice. Please enter 1, 2, or 3.\n")

except SystemExit:
    # clean exit after block message above
    pass
except:
    print("I'm Except")
