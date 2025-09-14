


import random
from enum import Enum

class AccountType(Enum):
    SAVINGS = "savings"
    CURRENT = "current"



class Bank:
    total_banks:int =0
    def __init__(self, bank_name, bank_type, bank_branch="jos"):
        self.name = bank_name
        self.bank_type = bank_type
        self.bank_branches: list[str] = [bank_branch]
        self.all_account: int = 0
        self.all_transaction: list[str] = []
firstbank =Bank("firstbank","commercial","lagos")
opay =Bank("opay","MFB","jos")
UBA=Bank("UBA","commercial","lagos")
class Account(Bank):
    def __init__(self, bank_name, bank_type, account_name,
                 balance, account_type: AccountType = AccountType.SAVINGS,
                 admin=False, bank_branch="jos"):

        super().__init__(bank_name, bank_type, bank_branch)

        self.account_name = account_name
        self.account_type = account_type
        self.balance = balance
        self.account_number = random.randint(100000000, 9999999999)
        self.transaction_count = 0
        self.transaction = []
        self.frozen = False
        self.admin = admin

        #self.all_account += 1
       #self.transaction. 

    def notify(self, message: str):
        return f"Notification: {message}"

    def check_frozen(self):
        if self.frozen:
            return self.notify("This account is frozen. No transactions allowed.")
        return None

    def deposit(self, amount):
        if (msg := self.check_frozen()):
            return msg
        if amount > 0:
            self.balance += amount
            return self.notify(f"Credit N{amount} To AC:{self.account_number}. Bal:N{self.balance}")
        return self.notify("Deposit amount must be positive.")

    def withdraw(self, amount):
        if (msg := self.check_frozen()):
            return msg
        if 0 < amount <= self.balance:
            self.balance -= amount
            return self.notify(f"Debit N{amount} From AC:{self.account_number}. Bal:N{self.balance}")
        return self.notify("Insufficient funds or invalid amount.")

    def transfer(self, target_account, amount):
        if (msg := self.check_frozen()):
            return msg
        if amount <= 0:
            return self.notify("Invalid transfer amount.")

        if amount <= self.balance:
            self.balance -= amount
            sender_msg = self.notify(f"Debit N{amount} To AC:{target_account.account_number}. Bal:N{self.balance}")

            target_account.balance += amount
            receiver_msg = target_account.notify(
                f"Credit N{amount} From AC:{self.account_number}. Bal:N{target_account.balance}"
            )

            return f"{sender_msg}\n{receiver_msg}"
        else:
            return self.notify("Transfer failed: insufficient funds.")

    def freeze_account(self, target_account):
        if not self.admin:
            return f"{self.account_name} is not an admin and cannot freeze accounts."
        target_account.frozen = True
        return f"Admin {self.account_name} has frozen {target_account.account_name}'s account."

    def unfreeze_account(self, target_account):
        if not self.admin:
            return f"{self.account_name} is not an admin and cannot unfreeze accounts."
        target_account.frozen = False
        return f"Admin {self.account_name} has unfrozen {target_account.account_name}'s account."



mp = Account("First Bank", "Commercial", "mp", 10000, AccountType.SAVINGS)
tosin = Account("Opay", "MFB", "tosin", 2000, AccountType.CURRENT)
yusuf =Account("UBA","commercial","yusuf",2000,AccountType.SAVINGS)

admin_acc = Account("CBN", "Regulator", "Admin1", 50000, AccountType.CURRENT, admin=True)

print(yusuf.deposit(3000))
#print(yusuf.transfer(mp, 1000))
print(mp.deposit(2000))
print(mp.withdraw(3000))
print(mp.transfer(tosin, 1500))
print(admin_acc.freeze_account(mp))     
print(mp.withdraw(500))                 
print(admin_acc.unfreeze_account(mp))   
print(mp.withdraw(500))
#print(mp.__dict__)
#rint(yusuf.__dict__)