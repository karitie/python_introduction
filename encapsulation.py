class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner=owner  
        self.balance =balance       

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: ${amount:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if self.balance>=amount:
            self.balance -= amount
            print(f"Withdrew: ${amount:.2f}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self.balance
    
    
# Example usage
account = BankAccount("John Doe", 1000)
account.deposit(500)
account.withdraw(200)
print(f"Current balance: ${account.get_balance():.2f}")
account.withdraw(2000)  # Attempt to withdraw more than the balance
