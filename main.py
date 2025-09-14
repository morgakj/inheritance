

"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""
import random
class BankAccount:
    def __init__(self,account_name,balance):
        self .account_name = account_name
        self.balance =balance
        self.account_number = random.randint(1000000000,99999999999)

    def deposit(self, amount):
            if amount >0:
                 self.balance +=amount
                 return self.balance
            else:
                return "invalid amount {amount}"
    def withdraw(self,amount):
        if amount > self.balance:
                return "insuficient amount"
        else:
            self.balance -=amount
            return self.balance
    def check_bal(self):
        return self.balance
just =BankAccount("yusuf",30000)
print(just.__dict__)
print(just.withdraw(35000))
print(just.deposit(300))
print(just.check_bal())