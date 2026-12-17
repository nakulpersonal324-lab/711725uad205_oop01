class SafeAccount:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0
        self._history = []

    @property
    def balance(self):
        return self._balance

    @property
    def history(self):
        return tuple(self._history)

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self._history.append(("deposit", amount))
        else:
            raise ValueError("Amount must be positive")

    def withdraw(self, amount):
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            self._history.append(("withdraw", amount))
        else:
            raise ValueError("Invalid withdrawal")

acc = SafeAccount("Asha")
acc.deposit(100)
acc.withdraw(30)

print(acc.balance)
print(acc.history)