name = input("Customer Name: ")
balance = float(input("Initial Balance: "))

choice = input("Deposit(d)/Withdraw(w): ")

if choice == "d":
    amount = float(input("Amount: "))
    balance = balance + amount
elif choice == "w":
    amount = float(input("Amount: "))
    balance = balance - amount

print("Updated Balance =", balance)
