# bank.py

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transaction_history = []
        if balance > 0:
            self.transaction_history.append(f"Account opened with Rs. {balance}")

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self.transaction_history.append(f"Deposited Rs. {amount}")
        print(f"Deposited Rs. {amount}. New balance: Rs. {self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.balance:
            print("Insufficient balance.")
            return False
        self.balance -= amount
        self.transaction_history.append(f"Withdrew Rs. {amount}")
        print(f"Withdrew Rs. {amount}. New balance: Rs. {self.balance}")
        return True

    def statement(self):
        print(f"\n--- Account Statement for {self.owner} ---")
        for item in self.transaction_history:
            print("-", item)
        print(f"Current Balance: Rs. {self.balance}")

    def __repr__(self):
        return f"BankAccount(owner='{self.owner}', balance={self.balance})"


class SavingsAccount(BankAccount):
    interest_rate = 0.035  # 3.5%

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.withdrawals_this_month = 0
        self.max_withdrawals = 3

    def withdraw(self, amount):
        if self.withdrawals_this_month >= self.max_withdrawals:
            print("Monthly withdrawal limit (3) reached.")
            return False
        success = super().withdraw(amount)
        if success:
            self.withdrawals_this_month += 1
        return success

    def add_interest(self):
        interest = round(self.balance * self.interest_rate, 2)
        self.balance += interest
        self.transaction_history.append(f"Interest added: Rs. {interest}")
        print(f"Interest of Rs. {interest} added. New balance: Rs. {self.balance}")

    def reset_monthly_limit(self):
        self.withdrawals_this_month = 0
        print("Monthly withdrawal limit reset to 0.")
