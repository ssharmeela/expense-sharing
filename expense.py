# Simple Google Pay Expense Sharing

users = {}
transactions = []

def add_user(name):
    users[name] = 0

def add_expense(paid_by, amount, participants, description, custom_split=None):
    if custom_split is None:
        split_amount = amount / len(participants)
        for person in participants:
            if person != paid_by:
                users[person] -= split_amount
                users[paid_by] += split_amount
    else:
        for person, share in custom_split.items():
            if person != paid_by:
                users[person] -= share
                users[paid_by] += share

    transactions.append(
        f"{description}: {paid_by} paid ₹{amount} for {participants}"
    )

def show_balances():
    print("\n--- BALANCES ---")
    for user, balance in users.items():
        print(user, ":", round(balance, 2))

def show_transactions():
    print("\n--- TRANSACTIONS ---")
    for t in transactions:
        print(t)



print("Google Pay Expense Sharing (Simple)")

n = int(input("Enter number of users: "))
for i in range(n):
    name = input(f"Enter user {i+1} name: ")
    add_user(name)

description = input("\nEnter expense description: ")
payer = input("Who paid? ")
amount = float(input("Enter total amount: "))

participants = input("Enter participants (comma separated): ").split(",")
participants = [p.strip() for p in participants]

choice = input("Equal split? (yes/no): ")

if choice == "yes":
    add_expense(payer, amount, participants, description)
else:
    custom_split = {}
    for p in participants:
        share = float(input(f"Enter amount for {p}: "))
        custom_split[p] = share
    add_expense(payer, amount, participants, description, custom_split)

show_transactions()
show_balances()
