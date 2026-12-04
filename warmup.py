def sum_even(numbers: list) -> int:
    sum = 0
    for i in numbers:
        if i % 2 == 0:
            sum += i
    
    return sum
    """Return the sum of all even integers in the list.
    Return 0 if the list is empty or has no even numbers.
    """
    # TODO (Commit 2): Implement this function
    pass

class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance
        # TODO (Commit 3): Store owner and initial balance
        

    def deposit(self, amount: float) -> bool:
        self.amount = amount
        if self.amount > 0:
            self.balance += self.amount
            return True
        else:
            return False
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        # TODO (Commit 3): Implement deposit
        

    def withdraw(self, amount: float) -> bool:
        self.amount = amount
        if self.balance > 0 and self.balance >= self.amount:
            self.balance -= self.amount
            return True
        else:
            return False
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        # TODO (Commit 3): Implement withdraw
        

    def get_balance(self) -> float:
        return self.balance
        """Return the current balance."""
        # TODO (Commit 3): Return balance1

BankAccount1 = BankAccount('jade',1000)
print(BankAccount1.get_balance())
BankAccount1.deposit(1000)
BankAccount1.withdraw(500)
print(BankAccount1.get_balance())