import datetime

# Show Welcome message
print("WELCOME TO MEST ATM")
print("Please insert your atm card")
# Ask user to insert the card
user_card_name = input("Enter your name>> ") 
user_card_number = int(input("Enter your serial number>> "))
# Ask user to enter their pin
user_pin = 4190
current_balance = 10000.00

# Initialize an empty list to store transaction history
transaction_history = []

def pin_authentication():
    while True:
        try:
            pin = int(input("Enter your pin>> "))
            if pin == user_pin:
                print("Login Successful")
                break
            else:
                print("Authentication Failed")
        except ValueError:
            print("Invalid pin - Try again!")
    return pin

pin_authentication()

def withdrawal():
    global current_balance
    try:
        amount = float(input("Enter the amount>> "))
        if amount <= 0:
            print("Invalid input. Amount must be greater than zero.")
        elif amount > current_balance:
            print("Insufficient balance")
        else:
            current_balance -= amount
            # Record the withdrawal transaction
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            transaction = {
                "type": "Withdrawal",
                "amount": amount,
                "balance": current_balance,
                "timestamp": timestamp
            }
            transaction_history.append(transaction)
            print("Withdrawal successful, please take your cash.")
    except ValueError:
        print("Invalid input. Please enter a numerical amount.")

def deposit():
    global current_balance
    try:
        amount = float(input("Enter the amount to deposit>> "))
        if amount <= 0:
            print("Invalid input. Amount must be greater than zero.")
        else:
            current_balance += amount
            # Record the deposit transaction
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            transaction = {
                "type": "Deposit",
                "amount": amount,
                "balance": current_balance,
                "timestamp": timestamp
            }
            transaction_history.append(transaction)
            print("Deposit successful.")
    except ValueError:
        print("Invalid input. Please enter a numerical amount.")

def display_history():
    if not transaction_history:
        print("No transactions to display.")
    else:
        print("\n--- Transaction History ---")
        for transaction in transaction_history:
            print(f"Type: {transaction['type']}")
            print(f"Amount: Ghs {transaction['amount']:.2f}")
            print(f"Balance: Ghs {transaction['balance']:.2f}")
            print(f"Timestamp: {transaction['timestamp']}\n")
        print("----------------------------")

# Display options
def choices():
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4. Transaction History")
        print("5. Exit")
        
        options = input("Choose an option>> ")
        if options == "1":
            print(f"Your balance is Ghs {current_balance:.2f}")
        elif options == "2":
            deposit() 
        elif options == "3":
            withdrawal()
        elif options == "4":
            display_history() 
        elif options == "5":
            print("Thank you for using MEST ATM. Goodbye!")
            break
        else:
            print("Invalid option. Please choose from the options.")

choices()
def log_transaction(transaction_type, amount):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    transaction = {
        "type": transaction_type,
        "amount": amount,
        "balance": current_balance,
        "timestamp": timestamp
    }
    transaction_history.append(transaction)

