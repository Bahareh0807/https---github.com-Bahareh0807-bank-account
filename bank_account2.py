"""Bank Account Management System (Phases 1-4)."""
class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self._history = []
        self.is_active = True       # must be True while the first balance is set
        self.balance = balance      # validated by the setter
        self.is_active = is_active
    # ---------- Properties ----------
    @property
    def balance(self):
        return self._balance
    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is blocked")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value
    @property
    def history(self):
        return self._history.copy()     # a copy protects the original list
    # ---------- Operations ----------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")
    def account_close(self):
        self.is_active = False
    # ---------- List-like behavior ----------
    def __len__(self):
        return len(self._history)
    def __getitem__(self, index):
        return self._history[index]
    # ---------- Display ----------
    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"
    def __repr__(self):
        status = "" if self.is_active else ", is_active=False"
        return f"BankAccount({self.owner!r}, {self.balance}{status})"
    # ---------- Operators ----------
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance
    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return BankAccount(f"{self.owner} & {other.owner}",
                           self.balance + other.balance)
    def __iadd__(self, amount):
        self.deposit(amount)
        return self
    # ---------- Type conversion ----------
    def __float__(self):
        return float(self.balance)
    def __bool__(self):
        return self.is_active and self.balance > 0
def main():
    print("--- 1. Create account ---")
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))
    print("\n--- 2. Transactions and history ---")
    account.deposit(2000)
    account.withdraw(1000)
    account += 1000
    print("History:", account.history)
    print("Number of transactions:", len(account))
    print("First:", account[0], "| Second:", account[1])
    copy = account.history
    copy.append("Fake transaction")
    print("History after editing the copy:", account.history)
    try:
        account.withdraw(100000)
    except ValueError as error:
        print("Error:", error)
    try:
        account.deposit(-50)
    except ValueError as error:
        print("Error:", error)
    print("\n--- 3. Negative balance ---")
    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)
    print("\n--- 4. Second account ---")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)
    print("\n--- 5. Comparison ---")
    print("account == acc2:", account == acc2)
    print("account > acc2:", account > acc2)
    print("\n--- 6. Addition ---")
    acc3 = account + acc2
    print(acc3)
    print("\n--- 7. Deactivation ---")
    account.account_close()
    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)
    print("\n--- 8. Type conversion and boolean ---")
    print(float(account))
    if account:
        print("The account is active and has a positive balance.")
    else:
        print("The account is inactive or has no balance.")
if __name__ == "__main__":
    main()